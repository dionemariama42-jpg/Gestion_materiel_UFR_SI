from django.db import models
from django.conf import settings
import uuid

class ConversationChat(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    utilisateur = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True
    )
    messages = models.JSONField(default=list)
    date_creation = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date_creation']
    
    def __str__(self):
        if self.utilisateur:
            return f"Conversation - {self.utilisateur.username}"
        return f"Conversation Anonyme - {str(self.id)[:8]}"