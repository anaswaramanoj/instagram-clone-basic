from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from insta.models import InstaUser, Post, Comment, Like


class InstaUserAdmin(BaseUserAdmin):
    search_fields = ['username']
    list_display = ['username', 'email', 'first_name', 'last_name',
                    'phone_number', 'blood_group']
    list_filter = ['username']


admin.site.register(InstaUser, InstaUserAdmin)

admin.site.register(Post)

admin.site.register(Comment)

admin.site.register(Like)
