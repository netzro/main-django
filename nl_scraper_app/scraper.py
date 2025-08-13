
# scraper.py
import requests
from bs4 import BeautifulSoup
import re
from urllib.parse import urljoin, urlparse
import logging

logger = logging.getLogger(__name__)

class NairalandScraper:
    def __init__(self):
        self.base_url = "https://www.nairaland.com"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    def extract_topic_id(self, url):
        """Extract topic ID from Nairaland URL"""
        try:
            # Pattern: /8496703/senator-wadada-dumps-sdp-defects
            match = re.search(r'/(\d+)/', url)
            return match.group(1) if match else None
        except:
            return None
    
    def scrape_homepage(self):
        """Scrape topics from Nairaland homepage"""
        try:
            response = self.session.get(self.base_url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            topics = []
            
            # Find the featured section
            featured_section = soup.find('td', class_='featured w')
            
            if featured_section:
                # Extract all links from featured section
                links = featured_section.find_all('a', href=True)
                
                for link in links:
                    href = link.get('href', '')
                    title = link.get_text(strip=True)
                    
                    # Skip empty titles or non-topic links
                    if not title or len(title) < 10:
                        continue
                        
                    # Convert relative URLs to absolute
                    full_url = urljoin(self.base_url, href)
                    
                    # Extract topic ID
                    topic_id = self.extract_topic_id(href)
                    
                    if topic_id:
                        topics.append({
                            'title': title,
                            'url': full_url,
                            'topic_id': topic_id,
                            'is_featured': True
                        })
            
            logger.info(f"Scraped {len(topics)} topics from homepage")
            return topics
            
        except requests.RequestException as e:
            logger.error(f"Error fetching homepage: {e}")
            return []
        except Exception as e:
            logger.error(f"Error parsing homepage: {e}")
            return []
    
    def scrape_section(self, section_path):
        """Scrape topics from a specific section"""
        try:
            url = urljoin(self.base_url, section_path)
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            topics = []
            
            # Find topic links (this may need adjustment based on section structure)
            topic_links = soup.find_all('a', href=re.compile(r'/\d+/'))
            
            for link in topic_links:
                href = link.get('href', '')
                title = link.get_text(strip=True)
                
                if not title or len(title) < 10:
                    continue
                
                full_url = urljoin(self.base_url, href)
                topic_id = self.extract_topic_id(href)
                
                if topic_id:
                    topics.append({
                        'title': title,
                        'url': full_url,
                        'topic_id': topic_id,
                        'is_featured': False
                    })
            
            logger.info(f"Scraped {len(topics)} topics from {section_path}")
            return topics
            
        except requests.RequestException as e:
            logger.error(f"Error fetching section {section_path}: {e}")
            return []
        except Exception as e:
            logger.error(f"Error parsing section {section_path}: {e}")
            return []

