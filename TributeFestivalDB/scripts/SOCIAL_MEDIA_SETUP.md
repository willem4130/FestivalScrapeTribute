# Social Media Data Collection Setup Guide

## 🎯 Overview

Two production-ready approaches for automating festival social media data collection:

1. **Apify Direct** - Powerful but expensive ($200-600/month)
2. **n8n Orchestration** - Cost-effective hybrid approach (Recommended)

---

## Option 1: Apify Direct Approach

### Pros ✅
- Handles anti-scraping measures
- Built-in proxy rotation
- Maintained scrapers for Facebook/Instagram
- Good for quick proof-of-concept

### Cons ❌
- Expensive at scale ($800-1500/month for 105 festivals)
- Legal risks with platform ToS
- Scrapers break when platforms update
- Limited to basic public data

### Setup Instructions

#### 1. Get Apify Account
```bash
# Sign up at https://apify.com
# Get API token from Settings > Integrations
```

#### 2. Install Dependencies
```bash
pip install apify-client requests
```

#### 3. Configure Environment
```bash
export APIFY_TOKEN='your_apify_token_here'
```

#### 4. Run Test Batch (5 festivals)
```bash
cd TributeFestivalDB/scripts
python apify_integration.py
```

#### 5. Monitor Costs
- Check Apify dashboard for compute unit usage
- Each festival ≈ 150-250 compute units
- Monitor at: https://console.apify.com/billing

### Cost Breakdown
```
Test (5 festivals):      $5-10
Small batch (20):        $40-80  
Full run (105):          $200-400
Monthly updates:         $800-1500
+ Proxy costs:           $200-400/month
```

### Important Limitations
- Facebook: Only public page info (no posts without login)
- Instagram: Profile info only (limited post data)
- Rate limits: ~50 festivals/hour maximum
- Success rate: 70-85% (platforms block some requests)

---

## Option 2: n8n Orchestration (RECOMMENDED)

### Pros ✅
- Much cheaper (n8n cloud: $20-50/month)
- Legal compliance easier to manage
- Flexible integration with multiple data sources
- Better error handling and monitoring

### Cons ❌
- Requires external scraper setup
- More complex initial configuration
- Need to manage multiple services

### Architecture
```
n8n Workflow → External Scraper → Database → Reporting
     ↓              ↓                ↓          ↓
  Schedule      Apify/Custom     MongoDB    Slack/Email
```

### Setup Instructions

#### 1. Set up n8n
```bash
# Option A: Self-hosted (FREE)
docker run -it --rm \
  --name n8n \
  -p 5678:5678 \
  -v ~/.n8n:/home/node/.n8n \
  docker.n8n.io/n8nio/n8n

# Option B: n8n Cloud ($20-50/month)
# Sign up at: https://n8n.io/cloud/
```

#### 2. Import Workflow
1. Open n8n at http://localhost:5678
2. Go to Workflows > Import
3. Upload `n8n_workflow.json`
4. Configure credentials:
   - MongoDB connection
   - Slack webhook (optional)
   - Email SMTP settings

#### 3. Set up Data Storage
```bash
# Using MongoDB (recommended)
docker run -d -p 27017:27017 \
  --name festival-mongo \
  -v mongo-data:/data/db \
  mongo:latest

# Or use PostgreSQL
docker run -d -p 5432:5432 \
  --name festival-postgres \
  -e POSTGRES_PASSWORD=yourpassword \
  postgres:latest
```

#### 4. Configure Scraper Service

##### Option A: Use Apify via n8n
- Add Apify credentials to n8n
- Workflow calls Apify actors
- Cost: $200-600/month

##### Option B: Custom Scraper (Cost-effective)
```python
# Create lightweight scraper service
# See: custom_scraper_service.py
pip install fastapi uvicorn beautifulsoup4 httpx
python custom_scraper_service.py
```

##### Option C: Hybrid Approach (BEST)
- Use free APIs where available
- Manual collection for top 20 festivals
- Apify only for difficult cases
- Cost: $50-150/month

#### 5. Set Environment Variables
```bash
# In n8n
APIFY_TOKEN=your_token
APIFY_API_URL=https://api.apify.com/v2
MONGODB_URL=mongodb://localhost:27017
ADMIN_EMAIL=your@email.com
SLACK_WEBHOOK=https://hooks.slack.com/...
```

#### 6. Test Workflow
1. Click "Execute Workflow" in n8n
2. Check MongoDB for stored data
3. Verify Slack/email notifications

### Monitoring & Maintenance

#### Weekly Tasks
- Check workflow execution logs
- Review data quality reports
- Update failed festival URLs

#### Monthly Tasks
- Analyze cost reports
- Update scraping strategies
- Add new festivals

#### Quarterly Tasks
- Review platform changes
- Update scraper configurations
- Audit data accuracy

---

## Option 3: Hybrid Smart Approach (RECOMMENDED)

### The 80/20 Strategy

#### Phase 1: Quick Wins (Week 1)
```python
# 1. Get easy data via APIs (FREE)
- Facebook Graph API: Basic page info
- Instagram Basic Display: Public metrics
- Manual collection: Top 20 festivals

# 2. Store in database
python social_media_enrichment.py --mode=api
```

#### Phase 2: Targeted Scraping (Week 2)
```python
# Only scrape what APIs can't provide
- Remaining 85 festivals
- Use Apify for 20 difficult ones
- Custom scraper for 65 easy ones

python apify_integration.py --festivals=difficult_list.json
```

#### Phase 3: Automation (Week 3)
```yaml
# Set up n8n for:
- Weekly API updates (free)
- Monthly scraping runs (paid)
- Alert on data issues
- Generate reports
```

### Cost Optimization Tips

1. **Batch Processing**
   ```python
   # Process in small batches to avoid rate limits
   BATCH_SIZE = 5
   DELAY_BETWEEN_BATCHES = 60  # seconds
   ```

2. **Cache Results**
   ```python
   # Don't re-scrape unchanged data
   if last_update < 7_days_ago:
       use_cached_data()
   ```

3. **Selective Updates**
   ```python
   # Only update active festivals
   if festival.next_event > today:
       update_social_metrics()
   ```

4. **Use Free Alternatives**
   - Social Blade API (limited free tier)
   - Facebook Graph API (basic data free)
   - Manual quarterly updates

---

## Implementation Roadmap

### Week 1: Setup & Testing
- [ ] Choose approach (recommend Hybrid)
- [ ] Set up n8n or direct Apify
- [ ] Test with 5 festivals
- [ ] Validate data quality

### Week 2: Scale Testing
- [ ] Process 20 festivals
- [ ] Monitor costs
- [ ] Optimize rate limits
- [ ] Handle errors

### Week 3: Full Deployment
- [ ] Process all 105 festivals
- [ ] Set up monitoring
- [ ] Create reports
- [ ] Document issues

### Week 4: Optimization
- [ ] Analyze cost/benefit
- [ ] Optimize expensive operations
- [ ] Plan maintenance schedule
- [ ] Train team

---

## Quick Start Commands

### Test Apify (5 festivals)
```bash
export APIFY_TOKEN='your_token'
cd TributeFestivalDB/scripts
python apify_integration.py --test-batch=5
```

### Run n8n Workflow
```bash
# Start n8n
docker-compose up -d

# Import workflow
curl -X POST http://localhost:5678/api/v1/workflows \
  -H "Content-Type: application/json" \
  -d @n8n_workflow.json

# Execute workflow
curl -X POST http://localhost:5678/api/v1/workflows/1/execute
```

### Manual Collection Script
```bash
# For manual data entry
python manual_social_update.py \
  --festival="Iconic Festival" \
  --facebook-followers=15000 \
  --instagram-followers=8500
```

---

## Troubleshooting

### Common Issues

1. **Apify: "Insufficient compute units"**
   - Solution: Upgrade plan or reduce batch size
   
2. **n8n: "Connection timeout"**
   - Solution: Increase timeout in HTTP Request node
   
3. **Facebook: "Page not found"**
   - Solution: Update URL, page may have moved
   
4. **Instagram: "Rate limited"**
   - Solution: Add delays between requests

### Support Resources

- Apify Discord: https://discord.gg/apify
- n8n Community: https://community.n8n.io
- This project: Create issue in GitHub

---

## Legal & Compliance

### Important Considerations

1. **Platform Terms of Service**
   - Facebook/Instagram prohibit automated scraping
   - Use official APIs where possible
   - Consider partnership agreements

2. **Data Protection (GDPR)**
   - Only collect public data
   - Don't store personal information
   - Implement data retention policies

3. **Best Practices**
   - Respect robots.txt
   - Use reasonable rate limits
   - Identify your bot properly
   - Cache data to minimize requests

---

## Recommended Approach Summary

**For Your Use Case (105 Festivals, Post Scraping Later):**

1. **Start with n8n + Hybrid approach**
2. **Use official APIs for basic data** (free)
3. **Manual collection for top 20** (1 hour work)
4. **Apify for difficult cases only** ($50-150/month)
5. **Build incrementally** - don't automate everything at once

**Expected Costs:**
- Initial setup: $50-100
- Monthly running: $50-150
- Compared to full Apify: Save $650-1350/month

**Time Investment:**
- Setup: 2-3 days
- Weekly maintenance: 1 hour
- Monthly optimization: 2-3 hours

---

*Remember: Start small, test thoroughly, scale gradually!*