from django.contrib import admin
from .models import Lesson, Assignment

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "description")

@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ("id", "lesson", "teacher", "student", "status", "assigned_at", "completed_at")
    list_filter = ("status", "assigned_at", "completed_at")
    search_fields = ("lesson__title", "teacher__username", "student__username")
