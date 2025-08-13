
# admin.py
from django.contrib import admin
from .models import ScrapedTopic

@admin.register(ScrapedTopic)
class ScrapedTopicAdmin(admin.ModelAdmin):
    list_display = ['title_short', 'topic_id', 'is_featured', 'scraped_at']
    list_filter = ['is_featured', 'scraped_at']
    search_fields = ['title', 'topic_id']
    readonly_fields = ['topic_id', 'scraped_at']
    list_per_page = 50
    
    def title_short(self, obj):
        return obj.title[:100] + "..." if len(obj.title) > 100 else obj.title
    title_short.short_description = 'Title'

