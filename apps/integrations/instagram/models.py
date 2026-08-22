from django.db import models

# Create your models here.

class InstagramAccount(models.Model):
    tenant = models.ForeignKey(
        "tenants.Tenant", on_delete=models.CASCADE, related_name="instagram_accounts"
    )
    ig_business_id = models.CharField(max_length=64, unique=True)
    ig_username = models.CharField(max_length=150)
    facebook_page_id = models.CharField(max_length=64)
    access_token = models.TextField()
    token_expires_at = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    connected_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [models.Index(fields=["ig_business_id"])]

    def __str__(self):
        return f"@{self.ig_username} ({self.tenant.name})"
