# views.py
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.views.generic import ListView
from django.db.models import Q
from .models import ScrapedTopic
from .scraper import NairalandScraper

class TopicListView(ListView):
    model = ScrapedTopic
    template_name = 'nl_scraper_app/topic_list.html'
    context_object_name = 'topics'
    paginate_by = 20
    
    def get_queryset(self):
        queryset = ScrapedTopic.objects.all()
        
        # Search functionality
        search_query = self.request.GET.get('search')
        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query)
            )
        
        # Filter by featured
        featured = self.request.GET.get('featured')
        if featured == 'true':
            queryset = queryset.filter(is_featured=True)
        
        return queryset.order_by('-scraped_at')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '')
        context['featured_filter'] = self.request.GET.get('featured', '')
        context['total_topics'] = ScrapedTopic.objects.count()
        context['featured_count'] = ScrapedTopic.objects.filter(is_featured=True).count()
        return context

def scrape_now(request):
    """AJAX endpoint to trigger scraping"""
    if request.method == 'POST':
        try:
            scraper = NairalandScraper()
            topics = scraper.scrape_homepage()
            
            saved_count = 0
            for topic_data in topics:
                topic, created = ScrapedTopic.objects.get_or_create(
                    topic_id=topic_data['topic_id'],
                    defaults={
                        'title': topic_data['title'],
                        'url': topic_data['url'],
                        'is_featured': topic_data.get('is_featured', False)
                    }
                )
                if created:
                    saved_count += 1
            
            return JsonResponse({
                'success': True,
                'message': f'Scraped {len(topics)} topics, saved {saved_count} new ones',
                'new_topics': saved_count
            })
        
        except Exception as e:
            return JsonResponse({
                'success': False,
                'message': f'Error: {str(e)}'
            })
    
    return JsonResponse({'success': False, 'message': 'Method not allowed'})

def topic_detail(request, topic_id):
    """View individual topic"""
    topic = get_object_or_404(ScrapedTopic, topic_id=topic_id)
    return render(request, 'nl_scraper_app/topic_detail.html', {'topic': topic})

