from rest_framework_simplejwt.authentication import JWTAuthentication
from django.contrib.auth.models import User

class MicroserviceJWTAuthentication(JWTAuthentication):
    def get_user(self, validated_token):
        user_id = validated_token.get('user_id')
        if not user_id:
            return None
        # Stub the user safely so Django doesn't fail on request.user operations
        user, _ = User.objects.get_or_create(id=user_id, defaults={'username': f'user_{user_id}'})
        return user
