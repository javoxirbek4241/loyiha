from django.contrib import admin
from .models import Notification, Action, Post

# Register your models here.

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    model=Post
    list_display=['body']
    
@admin.register(Action)
class ActionAdmin(admin.ModelAdmin):
    model = Action
    list_display = ['action_type', 'user', 'post', 'datetime']
    list_filter = ['action_type', 'datetime']
    search_fields = ['action_type', 'user__username', 'post__body']


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    model = Notification
    list_display = ['body', 'to', 'datetime', 'is_seen']
    list_filter = ['is_seen', 'datetime']
    search_fields = ['body', 'to__username']