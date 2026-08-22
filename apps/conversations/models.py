from django.db import models

# Create your models here.
from django.conf import settings

class Conversation(models.Model):
    STATUS_CHOICES = [
        ("bot", "Atendida por bot"),
        ("waiting_human", "Esperando agente humano"),
        ("human", "Atendida por humano"),
        ("closed", "Cerrada"),
    ]

    instagram_account = models.ForeignKey(
        "instagram.InstagramAccount", on_delete=models.CASCADE, related_name="conversations"
    )
    ig_user_id = models.CharField(max_length=64)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="bot")
    assigned_agent = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="conversations"
    )
    window_expires_at = models.DateTimeField(null=True, blank=True)
    last_message_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = [("instagram_account", "ig_user_id")]
        indexes = [models.Index(fields=["status"]), models.Index(fields=["window_expires_at"])]

    def __str__(self):
        return f"{self.ig_user_id} — {self.get_status_display()}"


class Message(models.Model):
    DIRECTION_CHOICES = [("in", "Entrante"), ("out", "Saliente")]
    SENDER_CHOICES = [("user", "Usuario"), ("bot", "Bot IA"), ("human", "Agente humano")]

    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name="messages")
    direction = models.CharField(max_length=3, choices=DIRECTION_CHOICES)
    sender_type = models.CharField(max_length=10, choices=SENDER_CHOICES)
    content = models.TextField()
    ig_message_id = models.CharField(max_length=100, blank=True)
    message_tag = models.CharField(max_length=30, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [models.Index(fields=["conversation", "created_at"])]


class MessageTagAudit(models.Model):
    message = models.OneToOneField(Message, on_delete=models.CASCADE, related_name="tag_audit")
    sent_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    reason = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)