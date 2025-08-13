
# apps.py
from django.apps import AppConfig

class ScraperConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'nl_scraper_app'
    verbose_name = 'Nairaland Scraper'