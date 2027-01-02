from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('', include('ideas.urls')),
]

# 업로드한 이미지를 개발 서버에서 보여 주기
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
