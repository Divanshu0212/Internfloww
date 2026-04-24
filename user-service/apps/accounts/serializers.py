from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = (
            'email', 'username', 'password', 'password2', 'role',
            'university', 'graduation_year',
            # Company fields
            'company_name', 'company_website', 'company_description',
            'company_industry', 'company_size',
        )
        extra_kwargs = {
            'company_name': {'required': False},
            'company_website': {'required': False},
            'company_description': {'required': False},
            'company_industry': {'required': False},
            'company_size': {'required': False},
        }

    def validate(self, attrs):
        if attrs['password'] != attrs.pop('password2'):
            raise serializers.ValidationError({"password": "Passwords don't match."})

        role = attrs.get('role', 'student')
        if role == 'company' and not attrs.get('company_name'):
            raise serializers.ValidationError(
                {"company_name": "Company name is required for company accounts."}
            )
        return attrs

    def create(self, validated_data):
        user = User.objects.create_user(
            email=validated_data['email'],
            username=validated_data['username'],
            password=validated_data['password'],
            role=validated_data.get('role', 'student'),
            university=validated_data.get('university', ''),
            graduation_year=validated_data.get('graduation_year'),
            company_name=validated_data.get('company_name', ''),
            company_website=validated_data.get('company_website', ''),
            company_description=validated_data.get('company_description', ''),
            company_industry=validated_data.get('company_industry', ''),
            company_size=validated_data.get('company_size', ''),
        )
        return user


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            'id', 'email', 'username', 'role', 'university',
            'graduation_year', 'avatar', 'bio', 'linkedin_url',
            'github_username', 'portfolio_url', 'is_verified',
            'company_name', 'company_website', 'company_description',
            'company_industry', 'company_size', 'company_logo_url',
            'created_at',
        )
        read_only_fields = ('id', 'email', 'is_verified', 'created_at')


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()


class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True, validators=[validate_password])
