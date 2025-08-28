#!/usr/bin/env python3
"""
Ticketmaster Discovery API - Following Official Documentation
Based on: https://developer.ticketmaster.com/products-and-docs/apis/discovery-api/v2/
"""

import json
import urllib.request
import urllib.parse
from datetime import datetime

# Your NEW Discovery API Consumer Key - This one works!
API_KEY = 'cBOSw7EQ9FBKlLy6qAOCtTXGzj9GJhjl'

def test_basic_call():
    """Test the most basic API call according to documentation"""
    
    print("🎫 Testing Ticketmaster Discovery API v2")
    print("=" * 50)
    
    # Exact format from documentation
    base_url = "https://app.ticketmaster.com/discovery/v2/events.json"
    
    # Simple test with just keyword and apikey
    params = {
        'apikey': API_KEY,
        'keyword': 'music',
        'size': '1'
    }
    
    # Build URL
    query_string = urllib.parse.urlencode(params)
    full_url = f"{base_url}?{query_string}"
    
    print(f"Testing URL: {full_url[:80]}...")
    print(f"API Key: {API_KEY[:15]}...")
    
    try:
        # Create request with headers
        request = urllib.request.Request(
            full_url,
            headers={
                'Accept': 'application/json',
                'User-Agent': 'Mozilla/5.0 (Tribute Festival Discovery)'
            }
        )
        
        with urllib.request.urlopen(request) as response:
            data = json.loads(response.read())
            print("\n✅ SUCCESS! API is working!")
            print(f"Response status: {response.status}")
            
            if '_embedded' in data and 'events' in data['_embedded']:
                event = data['_embedded']['events'][0]
                print(f"\nTest Event Found:")
                print(f"  Name: {event.get('name', 'Unknown')}")
                print(f"  Date: {event.get('dates', {}).get('start', {}).get('localDate', 'Unknown')}")
            
            return True
            
    except urllib.error.HTTPError as e:
        print(f"\n❌ HTTP Error {e.code}: {e.reason}")
        
        # Try to get error details
        try:
            error_data = json.loads(e.read())
            print(f"Error details: {json.dumps(error_data, indent=2)}")
            
            # Check if it's an OAuth issue
            if 'fault' in error_data:
                fault = error_data['fault']
                print(f"\nError Type: {fault.get('faultstring', 'Unknown')}")
                print(f"Detail: {fault.get('detail', {}).get('errorcode', 'Unknown')}")
                
                if 'oauth' in fault.get('faultstring', '').lower():
                    print("\n⚠️  This appears to be an OAuth app key!")
                    print("You need to create a new app WITHOUT OAuth selected.")
                    print("Go to: https://developer-acct.ticketmaster.com/")
                    print("Create a new app with ONLY 'Discovery API' checked")
        except:
            pass
            
        return False
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        return False

def search_tribute_events():
    """Search for tribute events if API is working"""
    
    print("\n🔍 Searching for Tribute Events...")
    print("-" * 50)
    
    base_url = "https://app.ticketmaster.com/discovery/v2/events.json"
    
    # Search for tribute events
    params = {
        'apikey': API_KEY,
        'keyword': 'tribute',
        'classificationName': 'Music',
        'size': '10',
        'countryCode': 'DE'  # Germany first
    }
    
    query_string = urllib.parse.urlencode(params)
    full_url = f"{base_url}?{query_string}"
    
    try:
        request = urllib.request.Request(
            full_url,
            headers={'Accept': 'application/json'}
        )
        
        with urllib.request.urlopen(request) as response:
            data = json.loads(response.read())
            
            if '_embedded' in data and 'events' in data['_embedded']:
                events = data['_embedded']['events']
                print(f"\n✅ Found {len(events)} tribute events in Germany!")
                
                for event in events[:5]:  # Show first 5
                    date = event.get('dates', {}).get('start', {}).get('localDate', 'Unknown')
                    name = event.get('name', 'Unknown')
                    
                    # Get venue
                    venue = 'Unknown'
                    if '_embedded' in event and 'venues' in event['_embedded']:
                        venue = event['_embedded']['venues'][0].get('name', 'Unknown')
                    
                    print(f"\n  📅 {date}: {name}")
                    print(f"     📍 {venue}")
                
                return True
            else:
                print("No tribute events found")
                return False
                
    except Exception as e:
        print(f"Search failed: {e}")
        return False

def main():
    """Main execution"""
    
    print("\n" + "=" * 50)
    print("TICKETMASTER DISCOVERY API TEST")
    print("Following Official Documentation")
    print("=" * 50)
    
    # First test basic connection
    if test_basic_call():
        # If successful, search for tribute events
        search_tribute_events()
        
        print("\n" + "=" * 50)
        print("✅ Your API key is working!")
        print("Ready to discover tribute festivals!")
    else:
        print("\n" + "=" * 50)
        print("❌ API Key Issue Detected")
        print("\nTROUBLESHOOTING STEPS:")
        print("1. Go to: https://developer-acct.ticketmaster.com/")
        print("2. Check your app settings")
        print("3. Make sure 'Discovery API' is selected")
        print("4. Make sure 'OAuth' is NOT selected")
        print("5. Try creating a new app with only Discovery API")
        print("\nYour current key appears to be from an OAuth app,")
        print("which won't work for Discovery API calls.")

if __name__ == "__main__":
    main()