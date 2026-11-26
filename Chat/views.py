
import os
import requests

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import ChatMessageSerializer


def extract_text(value):
    """Extract text from common AI response content formats."""

    if value is None:
        return None

    if isinstance(value, str):
        value = value.strip()
        return value or None

    if isinstance(value, list):
        parts = []

        for item in value:
            text = extract_text(item)
            if text:
                parts.append(text)

        return "\n".join(parts).strip() or None

    if isinstance(value, dict):
        # Common text/content fields
        for key in (
            "content",
            "text",
            "output_text",
            "generated_text",
            "response",
        ):
            if key in value:
                text = extract_text(value[key])
                if text:
                    return text

        # Some providers wrap text in nested fields
        for key in ("message", "answer", "output", "data", "result"):
            if key in value:
                text = extract_text(value[key])
                if text:
                    return text

    return None


def extract_ai_answer(data):
    """Extract the final assistant answer without using reasoning."""

    if not isinstance(data, dict):
        return extract_text(data)

    # OpenAI-compatible Chat Completions
    choices = data.get("choices")

    # Some APIs wrap the completion in result
    if not isinstance(choices, list):
        result = data.get("result")
        if isinstance(result, dict):
            choices = result.get("choices")

    if isinstance(choices, list):
        for choice in choices:
            if not isinstance(choice, dict):
                continue

            message = choice.get("message")

            if isinstance(message, dict):
                answer = extract_text(message.get("content"))
                if answer:
                    return answer

            answer = extract_text(choice.get("text"))
            if answer:
                return answer

    # Other common provider response formats
    for key in ("response", "output_text", "generated_text", "answer"):
        answer = extract_text(data.get(key))
        if answer:
            return answer

    result = data.get("result")
    if isinstance(result, dict):
        for key in ("response", "output", "content", "text"):
            answer = extract_text(result.get(key))
            if answer:
                return answer

    return None


class ChatAPIView(APIView):

    def get(self, request):
        return Response({
            "message": "Neurix AI is ready.",
            "method": "POST",
            "expected_body": {
                "message": "Salam, chno kat9dar dir?"
            },
        })

    def post(self, request):
        serializer = ChatMessageSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        account_id = os.getenv("CLOUDFLARE_ACCOUNT_ID")
        api_token = os.getenv("CLOUDFLARE_API_TOKEN")
        model = os.getenv(
            "CLOUDFLARE_AI_MODEL",
            "@cf/google/gemma-4-26b-a4b-it",
        )

        if not account_id or not api_token:
            return Response(
                {
                    "error": "Cloudflare credentials are missing.",
                    "details": (
                        "Check CLOUDFLARE_ACCOUNT_ID and "
                        "CLOUDFLARE_API_TOKEN in your .env file."
                    ),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        url = (
            "https://api.cloudflare.com/client/v4/accounts/"
            f"{account_id}/ai/v1/chat/completions"
        )

        payload = {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are Neurix AI, a helpful assistant. "
                        "Answer the user's question directly. "
                        "Reply in the same language as the user. "
                        "Do not return internal reasoning; provide "
                        "only the final answer."
                    ),
                },
                {
                    "role": "user",
                    "content": serializer.validated_data["message"],
                },
            ],
            "max_tokens": 1024,
        }

        try:
            response = requests.post(
                url,
                headers={
                    "Authorization": f"Bearer {api_token}",
                    "Content-Type": "application/json",
                },
                json=payload,
                timeout=90,
            )

            try:
                data = response.json()
            except ValueError:
                data = None

            # Handle HTTP/API errors
            if not response.ok:
                details = (
                    data
                    if data is not None
                    else response.text[:3000]
                )

                return Response(
                    {
                        "error": "Cloudflare AI request failed.",
                        "http_status": response.status_code,
                        "details": details,
                    },
                    status=status.HTTP_502_BAD_GATEWAY,
                )

            # Extract the final answer
            answer = extract_ai_answer(data)

            if answer:
                return Response(
                    {
                        "reply": answer,
                        "model": model,
                    },
                    status=status.HTTP_200_OK,
                )

            # Do not expose reasoning as the final answer.
            # Return safe diagnostic information instead.
            diagnostic = {
                "error": "The model did not return a usable final answer.",
                "model": model,
            }

            if isinstance(data, dict):
                choices = data.get("choices") or []
                if not choices and isinstance(data.get("result"), dict):
                    choices = data["result"].get("choices") or []

                if choices and isinstance(choices[0], dict):
                    diagnostic["finish_reason"] = choices[0].get(
                        "finish_reason"
                    )

                    message = choices[0].get("message")
                    if isinstance(message, dict):
                        diagnostic["content_is_empty"] = (
                            not message.get("content")
                        )

                diagnostic["usage"] = data.get("usage")

            else:
                diagnostic["details"] = (
                    response.text[:2000]
                    if data is None
                    else "Unexpected response format."
                )

            return Response(
                diagnostic,
                status=status.HTTP_502_BAD_GATEWAY,
            )

        except requests.Timeout:
            return Response(
                {"error": "Cloudflare AI request timed out."},
                status=status.HTTP_504_GATEWAY_TIMEOUT,
            )

        except requests.RequestException as exc:
            return Response(
                {
                    "error": "Could not connect to Cloudflare AI.",
                    "details": str(exc),
                },
                status=status.HTTP_502_BAD_GATEWAY,
            )
