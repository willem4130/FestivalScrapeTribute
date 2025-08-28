#!/usr/bin/env python3
"""
Ticketmaster Festival Discovery - No external dependencies required!
Uses only Python built-in libraries
"""

import json
import urllib.request
import urllib.parse
from datetime import datetime
import time

# Your Ticketmaster Discovery API key (Public APIs product)
API_KEY = 'cBOSw7EQ9FBKlLy6qAOCtTXGzj9GJhjl'  # Working Discovery API Key!

def search_ticketmaster():
    """Search Ticketmaster for tribute festivals using built-in libraries"""
    
    print("🎪 TICKETMASTER TRIBUTE FESTIVAL DISCOVERY")
    print("=" * 50)
    
    festivals = []
    base_url = "https://app.ticketmaster.com/discovery/v2/events.json"
    
    # Search keywords
    keywords = [
        'tribute festival',
        'tribute band',
        'Beatles tribute',
        'Queen tribute', 
        'ABBA tribute',
        'Elvis tribute'
    ]
    
    # Priority countries (your gaps)
    countries = {
        'DE': 'Germany',
        'GB': 'United Kingdom',
        'NL': 'Netherlands',
        'BE': 'Belgium',
        'FR': 'France',
        'ES': 'Spain'
    }
    
    # Search each country
    for country_code, country_name in countries.items():
        print(f"\n📍 Searching {country_name}...")
        
        for keyword in keywords:
            # Build query parameters
            params = {
                'apikey': API_KEY,
                'keyword': keyword,
                'countryCode': country_code,
                'classificationName': 'Music',
                'size': '20',
                'sort': 'date,asc'
            }
            
            # Construct URL with parameters
            query_string = urllib.parse.urlencode(params)
            full_url = f"{base_url}?{query_string}"
            
            try:
                # Make API request
                with urllib.request.urlopen(full_url) as response:
                    data = json.loads(response.read())
                    
                    if '_embedded' in data and 'events' in data['_embedded']:
                        events = data['_embedded']['events']
                        
                        for event in events:
                            event_name = event.get('name', '').lower()
                            
                            # Filter for tribute/cover events
                            if any(term in event_name for term in ['tribute', 'cover', 'homage']):
                                
                                # Get venue info
                                venue_name = 'Unknown'
                                city = 'Unknown'
                                
                                if '_embedded' in event and 'venues' in event['_embedded']:
                                    venue = event['_embedded']['venues'][0]
                                    venue_name = venue.get('name', 'Unknown')
                                    city = venue.get('city', {}).get('name', 'Unknown')
                                
                                # Get date info
                                event_date = event.get('dates', {}).get('start', {}).get('localDate', '')
                                event_time = event.get('dates', {}).get('start', {}).get('localTime', '')
                                
                                festival = {
                                    'name': event.get('name'),
                                    'url': event.get('url', ''),
                                    'date': event_date,
                                    'time': event_time,
                                    'venue': venue_name,
                                    'city': city,
                                    'country': country_name,
                                    'ticketmaster_id': event.get('id'),
                                    'discovered_at': datetime.now().isoformat()
                                }
                                
                                # Check for duplicates
                                if not any(f['ticketmaster_id'] == festival['ticketmaster_id'] for f in festivals):
                                    festivals.append(festival)
                                    print(f"  ✅ {event.get('name')} - {city} ({event_date})")
                
                # Be respectful with rate limiting
                time.sleep(0.3)
                    
            except Exception as e:
                print(f"  ⚠️ Error searching '{keyword}': {str(e)}")
                time.sleep(1)  # Wait longer on error
    
    return festivals

def save_results(festivals):
    """Save discovered festivals to JSON file"""
    
    # Sort by date
    festivals.sort(key=lambda x: x.get('date', ''))
    
    # Save to file
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"ticketmaster_discoveries_{timestamp}.json"
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(festivals, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 Saved {len(festivals)} discoveries to {filename}")
    
    # Print summary by country
    print("\n📊 SUMMARY BY COUNTRY:")
    print("-" * 30)
    country_counts = {}
    for festival in festivals:
        country = festival.get('country', 'Unknown')
        country_counts[country] = country_counts.get(country, 0) + 1
    
    for country, count in sorted(country_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"  {country}: {count} events")
    
    # Print upcoming events
    print("\n🎯 NEXT 10 UPCOMING EVENTS:")
    print("-" * 30)
    for festival in festivals[:10]:
        print(f"  {festival['date']}: {festival['name']} ({festival['city']})")
    
    return filename

def main():
    """Main execution"""
    
    print("\n🚀 Starting Ticketmaster discovery (FREE - 5000 requests/day limit)")
    print("This will take about 2-3 minutes...\n")
    
    # Discover festivals
    festivals = search_ticketmaster()
    
    if festivals:
        # Save results
        filename = save_results(festivals)
        
        print("\n✨ DISCOVERY COMPLETE!")
        print("=" * 50)
        print(f"🎉 Found {len(festivals)} tribute events/festivals!")
        print(f"📁 Results saved to: {filename}")
        print("\n💡 Next steps:")
        print("  1. Review the JSON file")
        print("  2. Compare with your 105 existing festivals")
        print("  3. Identify new discoveries")
        print("  4. Add to your database")
    else:
        print("\n⚠️ No festivals found. This is unusual.")
        print("Check your API key and internet connection.")

if __name__ == "__main__":
    main()