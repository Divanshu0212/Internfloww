from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/jobs/', include('apps.listings.urls')),
    path('api/jobs/search/', include('apps.search.urls')),
    path('api/jobs/alerts/', include('apps.alerts.urls')),
]
