from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/applications/', include('apps.applications.urls')),
    path('api/applications/documents/', include('apps.documents.urls')),
    path('api/applications/journal/', include('apps.journal.urls')),
    path('api/applications/calendar/', include('apps.calendar_feed.urls')),
]
