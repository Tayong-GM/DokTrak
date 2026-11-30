from django.apps import apps
from django.contrib import admin

from .models import PartnerInquiry


@admin.register(PartnerInquiry)
class PartnerInquiryAdmin(admin.ModelAdmin):
    list_display = ("organization", "contact_name", "office_count", "contact_info", "is_contacted", "created_at")
    list_filter = ("is_contacted", "office_count", "created_at")
    list_editable = ("is_contacted",)
    search_fields = ("organization", "contact_name", "contact_info")


app_models = apps.get_app_config('pages').get_models()
for model in app_models:
    if not admin.site.is_registered(model):
        admin.site.register(model)