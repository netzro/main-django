
# management/commands/scrape_nairaland.py
from django.core.management.base import BaseCommand
from django.db import IntegrityError
from .models import ScrapedTopic
from .scraper import NairalandScraper
import logging

logger = logging.getLogger(__name__)

class Command(BaseCommand):
    help = 'Scrape topics from Nairaland.com'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--section',
            type=str,
            help='Specific section to scrape (e.g., /politics, /business)',
        )
        parser.add_argument(
            '--homepage-only',
            action='store_true',
            help='Only scrape homepage featured topics',
        )
    
    def handle(self, *args, **options):
        scraper = NairalandScraper()
        total_saved = 0
        total_duplicates = 0
        
        if options['section']:
            # Scrape specific section
            topics = scraper.scrape_section(options['section'])
            section_name = options['section']
        elif options['homepage_only']:
            # Scrape homepage only
            topics = scraper.scrape_homepage()
            section_name = "homepage"
        else:
            # Scrape homepage by default
            topics = scraper.scrape_homepage()
            section_name = "homepage"
        
        self.stdout.write(f"Found {len(topics)} topics from {section_name}")
        
        # Save topics to database
        for topic_data in topics:
            try:
                topic, created = ScrapedTopic.objects.get_or_create(
                    topic_id=topic_data['topic_id'],
                    defaults={
                        'title': topic_data['title'],
                        'url': topic_data['url'],
                        'is_featured': topic_data.get('is_featured', False)
                    }
                )
                
                if created:
                    total_saved += 1
                    self.stdout.write(
                        self.style.SUCCESS(f"Saved: {topic.title[:80]}...")
                    )
                else:
                    total_duplicates += 1
                    
            except IntegrityError as e:
                total_duplicates += 1
                logger.warning(f"Duplicate topic: {topic_data['title'][:50]}...")
            except Exception as e:
                logger.error(f"Error saving topic {topic_data['title'][:50]}: {e}")
        
        self.stdout.write(
            self.style.SUCCESS(
                f"\nScraping completed!\n"
                f"New topics saved: {total_saved}\n"
                f"Duplicates skipped: {total_duplicates}"
            )
        )


