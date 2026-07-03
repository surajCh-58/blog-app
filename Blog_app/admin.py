from django.contrib import admin
from . models import Category,Blog,Comment
# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display=('name',)

    search_fields=('name',)
@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display=('title','authors','date','category','blog_img')

    search_fields=('category',)

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'title', 'content', 'blog', 'is_approved')

    list_filter=('is_approved',)

    actions = ['approve_comments','disapprove_comments']

    @admin.action(description='Approve selected comments')
    def approve_comments(self, request, queryset):
        queryset.update(is_approved=True)

    @admin.action(description='DisApprove selected comments')
    def disapprove_comments(self, request, queryset):
        queryset.update(is_approved=False)