from django.contrib import admin

from .models import TeamMember, FormDefinition, FormQuestion, FormSubmission, FormAnswer


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display  = ["name", "role", "order", "is_active"]
    list_editable = ["order", "is_active"]
    list_filter   = ["is_active"]
    search_fields = ["name", "role"]
    ordering      = ["order", "name"]


# ---------------------------------------------------------------------------
# Dynamic Form Builder
# ---------------------------------------------------------------------------

class FormQuestionInline(admin.TabularInline):
    model  = FormQuestion
    extra  = 1
    fields = ["order", "name", "label", "field_type", "required", "active", "options", "help_text"]
    ordering = ["order"]


@admin.register(FormDefinition)
class FormDefinitionAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]
    inlines      = [FormQuestionInline]


class FormAnswerInline(admin.TabularInline):
    model           = FormAnswer
    extra           = 0
    readonly_fields = ["question_name", "question_label", "value"]
    can_delete      = False

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(FormSubmission)
class FormSubmissionAdmin(admin.ModelAdmin):
    list_display   = ["form_definition", "get_full_name", "get_email", "get_phone", "created_at"]
    list_filter    = ["form_definition", "created_at"]
    search_fields  = ["answers__value"]
    readonly_fields = ["form_definition", "created_at", "ip_address"]
    inlines        = [FormAnswerInline]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False
