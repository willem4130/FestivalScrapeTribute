#!/usr/bin/env python3
"""
Test Ticketmaster API connection
"""

import urllib.request
import json

# Your API key from the screenshot
CONSUMER_KEY = 'I9A4ICdU1f0Pt6bojGCdQXJh8eqkV5nX'
CONSUMER_SECRET = 'HYFQhFXacAphfeSE'

def test_api():
    """Test basic API connection"""
    
    print("Testing Ticketmaster API connection...")
    print("=" * 50)
    
    # Try a simple search
    base_url = "https://app.ticketmaster.com/discovery/v2/events"
    
    # Test with just the consumer key (most common approach)
    test_url = f"{base_url}?apikey={CONSUMER_KEY}&keyword=music&size=1"
    
    print(f"Testing with Consumer Key: {CONSUMER_KEY[:10]}...")
    
    try:
        with urllib.request.urlopen(test_url) as response:
            data = json.loads(response.read())
            print("✅ API connection successful!")
            print(f"Response: {json.dumps(data, indent=2)[:500]}...")
            return True
    except Exception as e:
        print(f"❌ Error with Consumer Key: {e}")
        
    # Try with secret as apikey (less common but worth testing)
    test_url2 = f"{base_url}?apikey={CONSUMER_SECRET}&keyword=music&size=1"
    
    print(f"\nTesting with Consumer Secret: {CONSUMER_SECRET[:10]}...")
    
    try:
        with urllib.request.urlopen(test_url2) as response:
            data = json.loads(response.read())
            print("✅ API connection successful with secret!")
            print(f"Response: {json.dumps(data, indent=2)[:500]}...")
            return True
    except Exception as e:
        print(f"❌ Error with Consumer Secret: {e}")
    
    return False

if __name__ == "__main__":
    test_api()