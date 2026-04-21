from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/forums/', include('apps.forums.urls')),
    path('api/reviews/', include('apps.reviews.urls')),
    path('api/network/', include('apps.network.urls')),
]
