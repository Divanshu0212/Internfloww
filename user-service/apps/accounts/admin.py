from django.contrib import admin
from .models import User, SocialProfile

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('email', 'username', 'role', 'university', 'is_verified', 'created_at')
    list_filter = ('role', 'is_verified')
    search_fields = ('email', 'username', 'university')

@admin.register(SocialProfile)
class SocialProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'provider', 'created_at')
    list_filter = ('provider',)
