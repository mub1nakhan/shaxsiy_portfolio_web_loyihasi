from django.contrib import admin

from .models import About, BlogPost, ContactMessage, Project, Service, Skill


@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ("full_name", "role", "email", "is_active", "updated_at")
    list_filter = ("is_active",)
    search_fields = ("full_name", "role", "email")


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "level", "category", "is_featured", "updated_at")
    list_filter = ("is_featured", "category")
    search_fields = ("name", "category")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "is_featured", "order", "created_at")
    list_filter = ("is_featured",)
    search_fields = ("title", "summary", "tech_stack")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_active", "updated_at")
    list_filter = ("is_active",)
    search_fields = ("title", "description")


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "is_published", "published_at", "created_at")
    list_filter = ("is_published",)
    search_fields = ("title", "excerpt", "content")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "subject", "is_read", "created_at")
    list_filter = ("is_read",)
    search_fields = ("full_name", "email", "subject", "message")

# Register your models here.
