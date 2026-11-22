from django.contrib import admin
from .models import Post, Category, Tag, BlogRoll, Comment, Page


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'is_published', 'is_podcast', 'published_at', 'views')
    list_filter = ('is_published', 'is_podcast', 'category', 'created_at')
    search_fields = ('title', 'content')
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ('tags',)
    date_hierarchy = 'published_at'
    fieldsets = (
        (None, {
            'fields': ('title', 'slug', 'author', 'content', 'excerpt')
        }),
        ('دسته‌بندی و برچسب', {
            'fields': ('category', 'tags')
        }),
        ('پادکست', {
            'fields': ('is_podcast', 'audio_url', 'audio_duration'),
            'classes': ('collapse',)
        }),
        ('انتشار', {
            'fields': ('is_published', 'published_at', 'views')
        }),
    )


@admin.register(BlogRoll)
class BlogRollAdmin(admin.ModelAdmin):
    list_display = ('title', 'url', 'order', 'is_active')
    list_editable = ('order', 'is_active')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'post', 'is_approved', 'created_at')
    list_filter = ('is_approved', 'created_at')
    actions = ['approve_comments']

    @admin.action(description='تأیید نظرات انتخاب‌شده')
    def approve_comments(self, request, queryset):
        queryset.update(is_approved=True)


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'is_published', 'updated_at')
    prepopulated_fields = {'slug': ('title',)}
