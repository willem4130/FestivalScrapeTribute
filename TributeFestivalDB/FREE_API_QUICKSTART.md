# 🚀 FREE API Quick Start Guide

## 📋 Setup Priority (Easiest to Hardest)

### 1️⃣ Ticketmaster Discovery API (5 minutes) ⭐ RECOMMENDED
**Why first?** Easiest setup, best free tier (5000 requests/day), lots of music events

**Quick Setup:**
1. Go to: https://developer.ticketmaster.com/
2. Click "GET YOUR API KEY" (top right)
3. Register with email (instant approval)
4. Copy your API key from the dashboard
5. Add to `free_api_setup.py` line 17

**What you get:** Access to all Ticketmaster events across Europe

---

### 2️⃣ Eventbrite API (10 minutes) ⭐ RECOMMENDED
**Why second?** Great for smaller festivals, good European coverage

**Quick Setup:**
1. Go to: https://www.eventbrite.com/platform/api-keys
2. Sign in or create account
3. Go to: Account Settings → App Management
4. Click "Create App"
   - App Name: "Tribute Festival Discovery"
   - App URL: http://localhost (for testing)
5. Copy your "Private Token"
6. Add to `free_api_setup.py` line 14

**What you get:** 1000 requests/day, access to all public events

---

### 3️⃣ Facebook Graph API (15 minutes) ⚠️ OPTIONAL
**Why optional?** More complex setup, limited event search without page access

**Quick Setup:**
1. Go to: https://developers.facebook.com/
2. Click "Get Started" 
3. Create Facebook Developer Account
4. Create New App → Type: "Business"
5. In Graph API Explorer:
   - Select your app
   - Generate User Access Token
   - Add permissions: `pages_read_engagement`
6. Copy the access token
7. Add to `free_api_setup.py` line 15

**What you get:** 200 calls/hour, limited public event data

---

### 4️⃣ Meetup API ❌ SKIP
**Why skip?** Now requires $35/month Pro subscription
**Alternative:** Manual search on meetup.com for tribute events

---

## 🎯 Quick Win Strategy

### Step 1: Get Ticketmaster API Key (2 minutes)
```bash
# Just need an email address
# Instant approval
# 5000 free requests per day
```

### Step 2: Test with One API First
```bash
cd /Users/willemvandenberg/Development/FestivalScrapeTribute/TributeFestivalDB/scripts
python3 free_api_setup.py
```

### Step 3: Expected Results
- Ticketmaster alone: 30-50 tribute events
- Eventbrite added: +20-40 events  
- Total from free APIs: 50-90 events/festivals

---

## 🔍 Search Terms That Work

### High-Value Keywords
```python
# These get the best results:
"tribute festival"
"tribute band"
"Beatles tribute"
"Queen tribute" 
"ABBA tribute"
"Elvis tribute"
```

### Geographic Focus
```python
# Priority countries (your gaps):
"Germany tribute"
"UK tribute festival"
"Manchester tribute"
"Berlin tribute"
"Munich tribute festival"
```

---

## 💾 What Happens Next

1. **Script searches automatically** across all keywords
2. **Saves results** to `free_api_discoveries_[timestamp].json`
3. **You review** the discoveries
4. **We deduplicate** against your existing 105 festivals
5. **Add new ones** to your database

---

## ⏱️ Time Investment

- **Ticketmaster setup**: 2-5 minutes
- **Eventbrite setup**: 5-10 minutes  
- **Running searches**: 5 minutes
- **Total**: 15-20 minutes for 50+ festivals

---

## 🎁 Bonus: Manual Discovery Sites

While the APIs are running, check these free directories:

### Festival Directories (No API needed)
1. **Music Festival Wizard**: https://www.musicfestivalwizard.com/
   - Filter: "Tribute" in search
   - Manual copy: 20-30 festivals

2. **FestivalNet**: https://festivalnet.com/
   - Search: "tribute"
   - European festivals listed

3. **Festicket**: https://www.festicket.com/
   - Browse by country
   - Look for tribute acts

4. **eFestivals**: https://www.efestivals.co.uk/
   - UK focused
   - Good for finding tribute bands at mixed festivals

---

## 🚨 Common Issues & Solutions

### "API Key Invalid"
- Double-check you copied the entire key
- Some APIs need URL encoding of special characters
- Try regenerating the key

### "Rate Limit Exceeded"  
- Ticketmaster: 5000/day (unlikely to hit)
- Eventbrite: 1000/day
- Facebook: 200/hour
- Solution: Wait and retry, or spread over multiple days

### "No Results Found"
- Try broader search terms
- Remove year from search (gets current + future)
- Search by country instead of keyword

---

## 📊 Expected ROI

| Time Invested | Cost | Expected Festivals | Value |
|--------------|------|-------------------|-------|
| 20 minutes | $0 | 50-90 | €500+ |
| 1 hour (with manual) | $0 | 70-120 | €700+ |

---

## ✅ Ready to Start?

1. **Open this link**: https://developer.ticketmaster.com/
2. **Get your API key** (2 minutes)
3. **Run the script** 
4. **See festivals appear!**

No credit card needed. No costs. Just results.

---

## 💡 Pro Tips

1. **Start with Ticketmaster** - easiest and most festivals
2. **Run searches at different times** - some APIs return different results
3. **Save everything** - even duplicates help verify data
4. **Check tomorrow too** - new events added daily

---

## 🎯 Next Steps After Free APIs

Once you've exhausted free options (50-90 festivals found):
1. Review the $8 Bandsintown option (100+ more festivals)
2. Use $8 on RAG Web Browser for verification
3. Manual research on government tourism sites

But first - let's see what FREE gets you!