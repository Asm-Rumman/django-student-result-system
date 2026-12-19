from django.contrib import admin

from .models import Mark, Student, Subject


class MarkInline(admin.TabularInline):
    model = Mark
    extra = 1


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("roll", "name")
    inlines = [MarkInline]


admin.site.register(Subject)
