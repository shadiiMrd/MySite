from django.contrib import admin
from .models import Skill, SkillCategory


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1
    fields = ("name", "icon", "level", "show_level", "show_on_home", "order", "is_active")


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ("title", "order")
    list_editable = ("order",)
    inlines = [SkillInline]


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "level", "show_level", "show_on_home", "order", "is_active")
    list_filter = ("category", "is_active", "show_level")
    list_editable = ("level", "show_level", "show_on_home", "order", "is_active")
    search_fields = ("name",)
