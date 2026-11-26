
from rest_framework import serializers


class ChatMessageSerializer(serializers.Serializer):
    # الرسالة التي يرسلها المستخدم إلى الذكاء الاصطناعي
    message = serializers.CharField(
        max_length=4000,
        allow_blank=False,
        trim_whitespace=True,
    )
