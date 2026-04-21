import os
import re

auth_content = """from rest_framework_simplejwt.authentication import JWTAuthentication
from django.contrib.auth.models import User

class MicroserviceJWTAuthentication(JWTAuthentication):
    def get_user(self, validated_token):
        user_id = validated_token.get('user_id')
        if not user_id:
            return None
        # Stub the user safely so Django doesn't fail on request.user operations
        user, _ = User.objects.get_or_create(id=user_id, defaults={'username': f'user_{user_id}'})
        return user
"""

services = ['job-service', 'tracker-service', 'community-service', 'hackathon-service']

for service in services:
    auth_path = os.path.join(service, 'config', 'auth.py')
    with open(auth_path, 'w') as f:
        f.write(auth_content)
    
    settings_path = os.path.join(service, 'config', 'settings.py')
    with open(settings_path, 'r') as f:
        settings_text = f.read()
    
    # Replace default JWT auth with custom one
    settings_text = settings_text.replace(
        "'rest_framework_simplejwt.authentication.JWTAuthentication'",
        "'config.auth.MicroserviceJWTAuthentication'"
    )
    
    with open(settings_path, 'w') as f:
        f.write(settings_text)

print("Done updating auth backends.")
