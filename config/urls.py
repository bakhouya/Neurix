
# ========================================================================================
#  Imports requirements
# ========================================================================================
from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from rest_framework import permissions
# from drf_yasg.views import get_schema_view
# from drf_yasg import openapi
from django.conf import settings
from django.conf.urls.static import static

from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
# ========================================================================================
# 
# 
# 
# 
# ========================================================================================
# ========================================================================================
# schema_view = get_schema_view(
#     openapi.Info(
#         title="RestoCore API",
#         default_version='v1',
#         description="توثيق واجهة برمجة التطبيقات لتطبيق RestoCore",
#         terms_of_service="https://www.google.com/policies/terms/",
#         contact=openapi.Contact(email="support@restocore.com"),
#         license=openapi.License(name="MIT License"),
#     ),
#     public=True,
#     permission_classes=(permissions.AllowAny,),
# )
# ========================================================================================
# 
# 
# 
# 
# ========================================================================================
#  Custom 404 Handler 
# ========================================================================================
def api_404_handler(request, exception=None):
    if request.path.startswith('/api/'):
        return JsonResponse({
            "status": False,
            "message": "API endpoint not found",
            "path": request.path,
            "method": request.method,
        }, status=404)

    from django.views.defaults import page_not_found
    return page_not_found(request, exception)
# ========================================================================================
# 
# 
# 
# 
# ========================================================================================  
# Project URLs 
# ========================================================================================
urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/ai/", include("Chat.urls")),

    path("api/", include("accounts.urls")),
    path("api/", include("visitors.urls")),
    path("api/", include("web_settings.urls")),
    path("api/", include("contents.urls")),
    path("api/", include("portfolio.urls")),
    path("api/", include("catalogs.urls")),
    path("api/", include("projects.urls")),
    path("api/", include("booking.urls")),
    path("api/", include("notifications.urls")),

    # Swagger URLs
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
# ========================================================================================
# 
# 
# 
# 
# ========================================================================================
# ========================================================================================
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = api_404_handler
# ========================================================================================


