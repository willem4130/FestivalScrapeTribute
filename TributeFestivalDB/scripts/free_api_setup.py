#!/usr/bin/env python3
"""
Free API Setup and Festival Discovery Script
Zero cost discovery of tribute festivals using free API tiers
"""

import os
import json
import requests
from datetime import datetime, timedelta
from typing import Dict, List, Any
import time

# Configuration - Add your API keys here
API_KEYS = {
    'eventbrite': '',  # Get from: https://www.eventbrite.com/platform/api-keys
    'facebook': '',    # Get from: https://developers.facebook.com/apps
    'meetup': '',      # Get from: https://secure.meetup.com/meetup_api/key/
    'ticketmaster': 'I9A4ICdU1f0Pt6bojGCdQXJh8eqkV5nX'  # Your API key!
}

class FreeAPIFestivalDiscovery:
    """Discover tribute festivals using free API tiers"""
    
    def __init__(self):
        self.discovered_festivals = []
        self.search_keywords = [
            'tribute festival',
            'tribute band',
            'cover band festival',
            'Beatles tribute',
            'Queen tribute',
            'ABBA tribute',
            'Elvis tribute',
            'Rolling Stones tribute',
            'Pink Floyd tribute',
            'Bowie tribute',
            'U2 tribute',
            'Metallica tribute'
        ]
        self.target_countries = {
            'NL': 'Netherlands',
            'BE': 'Belgium', 
            'DE': 'Germany',
            'GB': 'United Kingdom',
            'FR': 'France',
            'ES': 'Spain',
            'IT': 'Italy',
            'AT': 'Austria',
            'CH': 'Switzerland'
        }
    
    def search_ticketmaster(self, api_key: str) -> List[Dict]:
        """Search Ticketmaster for tribute festivals"""
        if not api_key:
            print("⚠️  No Ticketmaster API key provided")
            return []
        
        print("\n🔍 Searching Ticketmaster Discovery API...")
        print("=" * 50)
        festivals = []
        base_url = "https://app.ticketmaster.com/discovery/v2/events.json"
        
        # Search by country codes for better coverage
        for country_code, country_name in self.target_countries.items():
            print(f"\n📍 Searching {country_name}...")
            
            for keyword in self.search_keywords:
                params = {
                    'apikey': api_key,
                    'keyword': keyword,
                    'countryCode': country_code,
                    'classificationName': 'Music',
                    'size': 50,  # Increased for better results
                    'sort': 'date,asc'
                }
                
                try:
                    response = requests.get(base_url, params=params)
                    
                    if response.status_code == 200:
                        data = response.json()
                        
                        if '_embedded' in data and 'events' in data['_embedded']:
                            events = data['_embedded']['events']
                            
                            for event in events:
                                # Filter for tribute/cover events
                                event_name = event.get('name', '').lower()
                                if any(term in event_name for term in ['tribute', 'cover', 'homage', 'celebration of']):
                                    
                                    # Extract venue info
                                    venue_info = {}
                                    if '_embedded' in event and 'venues' in event['_embedded']:
                                        venue = event['_embedded']['venues'][0]
                                        venue_info = {
                                            'venue_name': venue.get('name', 'Unknown'),
                                            'city': venue.get('city', {}).get('name', 'Unknown'),
                                            'country': venue.get('country', {}).get('name', country_name),
                                            'address': venue.get('address', {}).get('line1', '')
                                        }
                                    
                                    # Extract price info if available
                                    price_info = {}
                                    if 'priceRanges' in event:
                                        price = event['priceRanges'][0]
                                        price_info = {
                                            'min_price': price.get('min'),
                                            'max_price': price.get('max'),
                                            'currency': price.get('currency', 'EUR')
                                        }
                                    
                                    festival = {
                                        'name': event.get('name'),
                                        'url': event.get('url', ''),
                                        'date': event.get('dates', {}).get('start', {}).get('localDate', ''),
                                        'time': event.get('dates', {}).get('start', {}).get('localTime', ''),
                                        'location': venue_info.get('city', 'Unknown'),
                                        'country': venue_info.get('country', country_name),
                                        'venue': venue_info.get('venue_name', ''),
                                        'address': venue_info.get('address', ''),
                                        'price_range': price_info,
                                        'source': 'Ticketmaster',
                                        'ticketmaster_id': event.get('id'),
                                        'search_keyword': keyword,
                                        'discovered_at': datetime.now().isoformat()
                                    }
                                    
                                    # Avoid duplicates
                                    if not any(f['ticketmaster_id'] == festival['ticketmaster_id'] 
                                              for f in festivals):
                                        festivals.append(festival)
                                        print(f"  ✅ Found: {event.get('name')} - {venue_info.get('city')} ({event.get('dates', {}).get('start', {}).get('localDate', '')})")
                        
                    elif response.status_code == 429:
                        print("  ⚠️  Rate limit reached, waiting 2 seconds...")
                        time.sleep(2)
                    
                    # Small delay to be respectful
                    time.sleep(0.5)
                    
                except Exception as e:
                    print(f"  ❌ Error searching '{keyword}' in {country_name}: {str(e)}")
        
        print(f"\n📊 Total Ticketmaster discoveries: {len(festivals)} events")
        return festivals
    
    def search_eventbrite(self, api_key: str) -> List[Dict]:
        """Search Eventbrite for tribute festivals"""
        if not api_key:
            print("\n⚠️  No Eventbrite API key provided")
            print("    Get one at: https://www.eventbrite.com/platform/api-keys")
            return []
        
        print("\n🔍 Searching Eventbrite...")
        print("=" * 50)
        festivals = []
        base_url = "https://www.eventbriteapi.com/v3/events/search/"
        
        headers = {
            'Authorization': f'Bearer {api_key}'
        }
        
        for keyword in self.search_keywords[:5]:  # Limit to conserve API calls
            print(f"\n🔎 Searching for: {keyword}")
            params = {
                'q': keyword,
                'categories': '103',  # Music category
                'expand': 'venue,organizer',
                'sort_by': 'date'
            }
            
            try:
                response = requests.get(base_url, headers=headers, params=params)
                if response.status_code == 200:
                    data = response.json()
                    for event in data.get('events', []):
                        if any(term in event['name']['text'].lower() 
                               for term in ['tribute', 'cover']):
                            festivals.append({
                                'name': event['name']['text'],
                                'url': event['url'],
                                'date': event['start']['local'][:10],
                                'location': event.get('venue', {}).get('address', {}).get('city', 'Unknown'),
                                'country': event.get('venue', {}).get('address', {}).get('country', 'Unknown'),
                                'source': 'Eventbrite',
                                'description': event.get('description', {}).get('text', '')[:200],
                                'discovered_at': datetime.now().isoformat()
                            })
                            print(f"  ✅ Found: {event['name']['text']}")
                else:
                    print(f"  ⚠️  API error: {response.status_code}")
                
                time.sleep(0.5)  # Rate limiting
                
            except Exception as e:
                print(f"  ❌ Error: {str(e)}")
        
        print(f"\n📊 Total Eventbrite discoveries: {len(festivals)} events")
        return festivals
    
    def deduplicate_festivals(self, festivals: List[Dict]) -> List[Dict]:
        """Remove duplicate festivals based on name and date"""
        unique = []
        seen = set()
        
        for festival in festivals:
            # Create unique key from name and date
            key = f"{festival['name'].lower()}_{festival['date']}"
            if key not in seen:
                seen.add(key)
                unique.append(festival)
        
        return unique
    
    def save_discoveries(self):
        """Save discovered festivals to JSON file"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"free_api_discoveries_{timestamp}.json"
        
        # Deduplicate before saving
        self.discovered_festivals = self.deduplicate_festivals(self.discovered_festivals)
        
        # Sort by date
        self.discovered_festivals.sort(key=lambda x: x.get('date', ''))
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.discovered_festivals, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 Saved {len(self.discovered_festivals)} unique discoveries to {filename}")
        
        # Print summary by country
        print("\n📊 SUMMARY BY COUNTRY:")
        print("-" * 30)
        country_counts = {}
        for festival in self.discovered_festivals:
            country = festival.get('country', 'Unknown')
            country_counts[country] = country_counts.get(country, 0) + 1
        
        for country, count in sorted(country_counts.items(), key=lambda x: x[1], reverse=True):
            print(f"  {country}: {count} events")
        
        return filename

def main():
    """Main execution function"""
    print("🎪 FREE API TRIBUTE FESTIVAL DISCOVERY")
    print("=" * 50)
    
    discovery = FreeAPIFestivalDiscovery()
    
    # Check API keys
    ticketmaster_key = API_KEYS.get('ticketmaster')
    eventbrite_key = API_KEYS.get('eventbrite')
    
    print("\n📊 API STATUS:")
    print(f"  Ticketmaster:  {'✅ Ready' if ticketmaster_key else '❌ No key'}")
    print(f"  Eventbrite:    {'✅ Ready' if eventbrite_key else '❌ No key - Get at: https://www.eventbrite.com/platform/api-keys'}")
    
    # Start discovery
    if ticketmaster_key:
        print("\n🚀 Starting discovery process...")
        print("=" * 50)
        
        # Search Ticketmaster
        ticketmaster_festivals = discovery.search_ticketmaster(ticketmaster_key)
        discovery.discovered_festivals.extend(ticketmaster_festivals)
        
        # Search Eventbrite if available
        if eventbrite_key:
            eventbrite_festivals = discovery.search_eventbrite(eventbrite_key)
            discovery.discovered_festivals.extend(eventbrite_festivals)
        
        # Save results
        if discovery.discovered_festivals:
            filename = discovery.save_discoveries()
            
            print("\n✨ DISCOVERY COMPLETE!")
            print("=" * 50)
            print(f"🎉 Found {len(discovery.discovered_festivals)} unique tribute events/festivals!")
            print(f"📁 Results saved to: {filename}")
            print("\n💡 Next steps:")
            print("  1. Review the discoveries in the JSON file")
            print("  2. Compare with your existing 105 festivals")
            print("  3. Add new ones to your database")
            print("  4. Consider getting Eventbrite API for more results")
        else:
            print("\n⚠️  No festivals found. This is unusual - check your internet connection.")
    else:
        print("\n❌ No API keys configured!")
        print("Please add your Ticketmaster API key to line 17 of this script")

if __name__ == "__main__":
    main()