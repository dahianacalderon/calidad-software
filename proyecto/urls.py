from django.contrib import admin
from django.urls import path
from apy.views import inicio,evaluar,video
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio, name='inicio'),
    path('inicio/', inicio, name='inicio_url'),  # <-- esta línea
    path('evaluar/', evaluar, name='evaluar'),
    path('video/', video, name='video'),
    
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)