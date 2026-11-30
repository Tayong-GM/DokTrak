from django.conf import settings
from django.db import models
from .document_model import Document, Transfer  # noqa: F401  (imported so Django registers these models)


class DepartmentProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="department_profile")
    department = models.CharField(max_length=120, blank=True)

    def __str__(self):
        return f"{self.user} — {self.department or 'No department'}"


class PartnerInquiry(models.Model):
    OFFICE_COUNT_CHOICES = [
        ("1-10", "1 – 10 offices"),
        ("11-25", "11 – 25 offices"),
        ("25+", "25+ offices"),
    ]

    organization = models.CharField(max_length=200)
    contact_name = models.CharField(max_length=150)
    office_count = models.CharField(max_length=10, choices=OFFICE_COUNT_CHOICES, default="1-10")
    contact_info = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    is_contacted = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "Partner inquiries"

    def __str__(self):
        return f"{self.organization} ({self.contact_name})"