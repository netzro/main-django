# models.py
from django.db import models
from django.utils import timezone

class ScrapedTopic(models.Model):
    title = models.CharField(max_length=500)
    url = models.URLField(unique=True)
    topic_id = models.CharField(max_length=20, unique=True)
    scraped_at = models.DateTimeField(default=timezone.now)
    is_featured = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-scraped_at']
        
    def __str__(self):
        return self.title[:100]

