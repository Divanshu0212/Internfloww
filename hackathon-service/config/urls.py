from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/hackathons/', include('apps.events.urls')),
    path('api/hackathons/hosting/', include('apps.hosting.urls')),
    path('api/hackathons/teams/', include('apps.teams.urls')),
    path('api/hackathons/registrations/', include('apps.registrations.urls')),
]
