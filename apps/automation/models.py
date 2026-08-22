from django.db import models

# Create your models here.

class CommentAutomationRule(models.Model):
    instagram_account = models.ForeignKey(
        "instagram.InstagramAccount", on_delete=models.CASCADE, related_name="comment_rules"
    )
    trigger_keyword = models.CharField(max_length=100)
    ig_post_id = models.CharField(max_length=64, blank=True)
    dm_template = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"'{self.trigger_keyword}' — {self.instagram_account.ig_username}"
