#!/usr/bin/env python3
"""
Apify Integration for Festival Social Media Data Collection
Version 2.0.0 - Production Ready Implementation
"""

import json
import time
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import os
from pathlib import Path
from apify_client import ApifyClient
import requests

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ApifyFestivalScraper:
    """
    Production-ready Apify integration for festival social media scraping
    """
    
    def __init__(self, api_token: str, database_path: str):
        """
        Initialize Apify client and database connection
        
        Args:
            api_token: Your Apify API token
            database_path: Path to tribute_festivals_v1.0.0.json
        """
        self.client = ApifyClient(api_token)
        self.database_path = Path(database_path)
        self.data = self.load_database()
        
        # Apify Actor IDs for social platforms
        self.actors = {
            'facebook': 'apify/facebook-pages-scraper',
            'instagram': 'apify/instagram-scraper',
            'facebook_events': 'apify/facebook-events-scraper'
        }
        
        # Cost tracking
        self.compute_units_used = 0
        self.cost_per_unit = 0.025  # $25 per 1000 units
        
    def load_database(self) -> dict:
        """Load the festival database"""
        with open(self.database_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def prepare_facebook_urls(self, festivals: List[dict]) -> List[str]:
        """Extract and validate Facebook URLs from festival data"""
        urls = []
        
        for festival in festivals:
            facebook = festival.get('contact', {}).get('facebook')
            if facebook:
                # Convert handle to URL
                if not facebook.startswith('http'):
                    facebook = facebook.strip('@')
                    url = f"https://www.facebook.com/{facebook}"
                else:
                    url = facebook
                
                urls.append({
                    'festival_id': festival.get('id'),
                    'festival_name': festival.get('name'),
                    'url': url
                })
        
        return urls
    
    def scrape_facebook_batch(self, urls: List[Dict], batch_size: int = 10) -> List[Dict]:
        """
        Scrape Facebook pages in batches to manage costs
        
        Args:
            urls: List of URL dictionaries with festival info
            batch_size: Number of pages to scrape per run
        """
        results = []
        
        for i in range(0, len(urls), batch_size):
            batch = urls[i:i+batch_size]
            logger.info(f"Processing batch {i//batch_size + 1} of {len(urls)//batch_size + 1}")
            
            # Prepare input for Apify actor
            run_input = {
                "startUrls": [{"url": item['url']} for item in batch],
                "resultsLimit": 1,  # Only get page info, not posts
                "includeReviews": False,
                "includeServices": False,
                "includePosts": False,  # Set to True if you want posts
                "postsLimit": 0,
                "proxyConfig": {
                    "useApifyProxy": True,
                    "apifyProxyGroups": ["RESIDENTIAL"],  # Better success rate
                    "apifyProxyCountry": "NL"  # Use Netherlands proxies
                }
            }
            
            try:
                # Start the actor
                run = self.client.actor(self.actors['facebook']).call(
                    run_input=run_input,
                    timeout_secs=300,
                    memory_mbytes=256
                )
                
                # Get results
                for item in self.client.dataset(run["defaultDatasetId"]).iterate_items():
                    # Find matching festival
                    festival_match = next(
                        (f for f in batch if item.get('url', '').startswith(f['url'].split('?')[0])),
                        None
                    )
                    
                    if festival_match:
                        results.append({
                            'festival_id': festival_match['festival_id'],
                            'festival_name': festival_match['festival_name'],
                            'platform': 'facebook',
                            'data': {
                                'followers': item.get('likes', 0),
                                'page_likes': item.get('likes', 0),
                                'page_name': item.get('name'),
                                'category': item.get('categories', []),
                                'verified': item.get('verified', False),
                                'about': item.get('about'),
                                'scraped_at': datetime.now().isoformat()
                            }
                        })
                
                # Track costs
                self.compute_units_used += run.get('usage', {}).get('COMPUTE_UNITS', 0)
                
                # Rate limiting
                time.sleep(5)
                
            except Exception as e:
                logger.error(f"Error processing batch: {e}")
                
                # Add failed items to results with error
                for item in batch:
                    results.append({
                        'festival_id': item['festival_id'],
                        'festival_name': item['festival_name'],
                        'platform': 'facebook',
                        'error': str(e),
                        'scraped_at': datetime.now().isoformat()
                    })
        
        return results
    
    def scrape_instagram_profiles(self, handles: List[str]) -> List[Dict]:
        """
        Scrape Instagram profiles for follower counts
        
        Args:
            handles: List of Instagram handles (without @)
        """
        results = []
        
        # Instagram scraper configuration
        run_input = {
            "directUrls": [f"https://www.instagram.com/{handle}/" for handle in handles],
            "resultsType": "profiles",  # Only get profile info
            "resultsLimit": 1,
            "proxyConfig": {
                "useApifyProxy": True,
                "apifyProxyGroups": ["RESIDENTIAL"]
            }
        }
        
        try:
            # Run Instagram scraper
            run = self.client.actor(self.actors['instagram']).call(
                run_input=run_input,
                timeout_secs=300,
                memory_mbytes=512
            )
            
            # Process results
            for item in self.client.dataset(run["defaultDatasetId"]).iterate_items():
                results.append({
                    'handle': item.get('username'),
                    'platform': 'instagram',
                    'data': {
                        'followers': item.get('followersCount', 0),
                        'following': item.get('followingCount', 0),
                        'posts_count': item.get('postsCount', 0),
                        'bio': item.get('biography'),
                        'verified': item.get('verified', False),
                        'is_business': item.get('isBusinessAccount', False),
                        'scraped_at': datetime.now().isoformat()
                    }
                })
            
            # Track costs
            self.compute_units_used += run.get('usage', {}).get('COMPUTE_UNITS', 0)
            
        except Exception as e:
            logger.error(f"Instagram scraping error: {e}")
            
        return results
    
    def scrape_facebook_events(self, page_urls: List[str]) -> List[Dict]:
        """
        Scrape upcoming events from Facebook pages
        
        Args:
            page_urls: List of Facebook page URLs
        """
        results = []
        
        run_input = {
            "startUrls": [{"url": url} for url in page_urls],
            "maxEvents": 10,
            "proxyConfig": {
                "useApifyProxy": True,
                "apifyProxyGroups": ["RESIDENTIAL"]
            }
        }
        
        try:
            run = self.client.actor(self.actors['facebook_events']).call(
                run_input=run_input,
                timeout_secs=300
            )
            
            for item in self.client.dataset(run["defaultDatasetId"]).iterate_items():
                results.append({
                    'event_name': item.get('name'),
                    'date': item.get('startDate'),
                    'location': item.get('location'),
                    'interested_count': item.get('interestedCount', 0),
                    'going_count': item.get('goingCount', 0),
                    'ticket_url': item.get('ticketUrl'),
                    'scraped_at': datetime.now().isoformat()
                })
            
            self.compute_units_used += run.get('usage', {}).get('COMPUTE_UNITS', 0)
            
        except Exception as e:
            logger.error(f"Event scraping error: {e}")
            
        return results
    
    def update_database_with_social(self, social_data: List[Dict]):
        """Update the festival database with scraped social media data"""
        
        # Create a mapping of festival_id to social data
        social_map = {item['festival_id']: item for item in social_data}
        
        # Update each festival in the database
        updated_count = 0
        for country in self.data.get('festivals', {}).values():
            for category in country.values():
                for festival in category:
                    if festival['id'] in social_map:
                        if 'social_metrics' not in festival:
                            festival['social_metrics'] = {}
                        
                        social_item = social_map[festival['id']]
                        platform = social_item['platform']
                        
                        festival['social_metrics'][platform] = social_item.get('data', {})
                        updated_count += 1
        
        logger.info(f"Updated {updated_count} festivals with social data")
        
        # Update metadata
        self.data['metadata']['last_modified'] = datetime.now().isoformat()
        self.data['metadata']['social_media_added'] = True
        self.data['metadata']['version'] = "2.0.0"
        
    def save_enhanced_database(self):
        """Save the database with social media data"""
        timestamp = datetime.now().strftime("%Y%m%d")
        output_dir = self.database_path.parent.parent / f"v2.0.0_{timestamp}"
        output_dir.mkdir(exist_ok=True)
        
        output_file = output_dir / "tribute_festivals_v2.0.0.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)
        
        logger.info(f"Saved enhanced database to {output_file}")
        
        # Save cost report
        self.save_cost_report(output_dir)
    
    def save_cost_report(self, output_dir: Path):
        """Generate a cost report for the scraping run"""
        total_cost = self.compute_units_used * self.cost_per_unit
        
        report = {
            "scraping_report": {
                "date": datetime.now().isoformat(),
                "compute_units_used": self.compute_units_used,
                "estimated_cost_usd": round(total_cost, 2),
                "cost_per_festival": round(total_cost / len(self.data.get('festivals', {}).get('netherlands', {}).get('dedicated_tribute', [])), 2),
                "recommendations": [
                    "Consider monthly scraping instead of weekly to reduce costs",
                    "Focus on top 50 festivals for frequent updates",
                    "Use basic proxy for initial tests, residential for production"
                ]
            }
        }
        
        report_file = output_dir / "apify_cost_report.json"
        with open(report_file, 'w') as f:
            json.dump(report, f, indent=2)
        
        logger.info(f"Cost report saved. Estimated cost: ${total_cost:.2f}")


def main():
    """Main execution with error handling and cost management"""
    
    # Configuration
    APIFY_TOKEN = os.getenv('APIFY_TOKEN', 'YOUR_APIFY_TOKEN_HERE')
    DB_PATH = "/Users/willemvandenberg/Development/FestivalScrapeTribute/TributeFestivalDB/v1.0.0_20250127/tribute_festivals_v1.0.0.json"
    
    if APIFY_TOKEN == 'YOUR_APIFY_TOKEN_HERE':
        print("⚠️  Please set your Apify API token in the environment variable APIFY_TOKEN")
        print("   export APIFY_TOKEN='your_actual_token'")
        return
    
    # Initialize scraper
    scraper = ApifyFestivalScraper(APIFY_TOKEN, DB_PATH)
    
    # Load Netherlands festivals as test batch
    nl_festivals = []
    for category in scraper.data.get('festivals', {}).get('netherlands', {}).values():
        nl_festivals.extend(category)
    
    print(f"Found {len(nl_festivals)} Netherlands festivals")
    
    # Start with small test batch
    TEST_BATCH = nl_festivals[:5]  # Start with 5 festivals
    
    # Get Facebook URLs
    fb_urls = scraper.prepare_facebook_urls(TEST_BATCH)
    print(f"Prepared {len(fb_urls)} Facebook URLs")
    
    # Scrape Facebook data
    print("Starting Facebook scraping...")
    fb_results = scraper.scrape_facebook_batch(fb_urls, batch_size=5)
    print(f"Scraped {len(fb_results)} Facebook pages")
    
    # Update database
    scraper.update_database_with_social(fb_results)
    
    # Save results
    scraper.save_enhanced_database()
    
    print("\n✅ Scraping complete!")
    print(f"   Compute units used: {scraper.compute_units_used}")
    print(f"   Estimated cost: ${scraper.compute_units_used * scraper.cost_per_unit:.2f}")
    print("\n📁 Enhanced database saved to v2.0.0 folder")


if __name__ == "__main__":
    main()