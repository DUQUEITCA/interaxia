from django.db import models

# Create your models here.

class KnowledgeBase(models.Model):
    tenant = models.ForeignKey(
        "tenants.Tenant", on_delete=models.CASCADE, related_name="knowledge_bases"
    )
    name = models.CharField(max_length=150)
    vector_collection_name = models.CharField(max_length=100, unique=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} — {self.tenant.name}"


class KnowledgeDocument(models.Model):
    SOURCE_CHOICES = [("faq", "FAQ"), ("catalogo", "Catálogo"), ("pdf", "PDF"), ("texto", "Texto libre")]

    knowledge_base = models.ForeignKey(
        KnowledgeBase, on_delete=models.CASCADE, related_name="documents"
    )
    title = models.CharField(max_length=200)
    source_type = models.CharField(max_length=20, choices=SOURCE_CHOICES)
    content = models.TextField(blank=True)
    file = models.FileField(upload_to="knowledge_docs/", null=True, blank=True)
    indexed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
