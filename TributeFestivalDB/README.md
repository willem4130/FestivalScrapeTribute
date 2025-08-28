# Tribute Festival Database Documentation

## Database Structure & Version Control

### Current Version: v1.0.0 (2025-01-27)

## 📁 Directory Structure

```
TributeFestivalDB/
├── README.md                     # This documentation file
├── NAMING_CONVENTIONS.md         # Detailed naming rules
├── CHANGELOG.md                  # Version history
├── v1.0.0_20250127/             # Current version
│   ├── tribute_festivals_v1.0.0.json    # Master JSON database
│   ├── tribute_festivals_v1.0.0.csv     # CSV export
│   ├── tribute_festivals_v1.0.0.xlsx    # Excel export
│   ├── tribute_festivals_complete.html  # Full HTML view
│   └── metadata_v1.0.0.json            # Version metadata
├── v2.0.0_YYYYMMDD/             # Future version (with social media)
├── raw_scrapes/                 # Original unprocessed data
│   └── Tribute Festivals Nederland_Claude Desktop.md
├── archive/                     # Deprecated versions
├── exports/                     # Custom exports
└── documentation/              # Additional docs
```

## 🔤 Naming Conventions

### Version Numbers
- Format: `vMAJOR.MINOR.PATCH_YYYYMMDD`
- Example: `v1.0.0_20250127`

### Version Rules
- **MAJOR**: Incompatible schema changes
- **MINOR**: New data fields added (backwards compatible)
- **PATCH**: Data updates, corrections

### File Naming
```
tribute_festivals_v{VERSION}.{FORMAT}
```

Examples:
- `tribute_festivals_v1.0.0.json` - Master database
- `tribute_festivals_v1.0.0_netherlands_only.csv` - Filtered export
- `tribute_festivals_v1.0.0_premium_tier.xlsx` - Subset

### Festival IDs
- Format: `{COUNTRY}{NUMBER}`
- Examples: `NL001`, `BE015`, `DE020`
- Sequential within country
- Never reuse IDs

## 📊 Database Schema v1.0

### Festival Object Structure
```json
{
  "id": "NL001",                    // Unique identifier
  "name": "Festival Name",          // Official name
  "location": {
    "city": "City",
    "country": "Country",
    "venue_type": "Type"
  },
  "capacity": {
    "min": 1000,
    "max": 5000
  },
  "dates": {
    "2025": "2025-05-10",          // ISO format
    "frequency": "Annual"
  },
  "budget": {
    "min_eur": 5000,
    "max_eur": 15000,
    "currency": "EUR"
  },
  "contact": {
    "website": "domain.nl",
    "email": "email@domain.nl",
    "facebook": "@handle",
    "instagram": "@handle",
    "phone": "+31..."
  },
  "programming": {
    "type": "100% tribute",
    "recent_acts": [],
    "genres": []
  },
  "notes": "Additional info",
  "last_verified": "2025-01-27"    // ISO date
}
```

## 🔄 Update Procedures

### Adding New Festivals
1. Assign next available ID in country sequence
2. Follow schema structure exactly
3. Verify all URLs are working
4. Set `last_verified` to current date

### Updating Existing Data
1. Keep original ID
2. Update `last_verified` date
3. Add note about what changed
4. Increment PATCH version

### Adding New Fields (v2.0)
1. Increment MINOR version
2. Update schema documentation
3. Backfill existing records with null/default
4. Example planned fields:
   ```json
   "social_metrics": {
     "facebook_followers": 12500,
     "instagram_followers": 8200,
     "last_post_date": "2025-01-15",
     "engagement_rate": 0.045,
     "verified_account": true
   }
   ```

## 🏷️ Data Categories

### By Programming Type
- `dedicated_tribute` - 100% tribute programming
- `regional_festivals` - Mixed programming
- `city_festivals` - Municipal events
- `indoor_venues` - Year-round venues
- `corporate_events` - Business entertainment
- `holiday_parks` - Resort entertainment
- `kermis_events` - Traditional fairs

### By Budget Tier
- **Entry**: €3K-€5K
- **Standard**: €5K-€10K
- **Premium**: €10K-€15K
- **Elite**: €15K-€25K
- **Major**: €25K+

### By Country
- `NL` - Netherlands (Primary Market)
- `BE` - Belgium (Secondary Market)
- `DE` - Germany (Adjacent Market)
- `FR` - France (Tertiary Market)

## 📈 Planned Enhancements

### v1.1.0 - Data Corrections
- Fix any incorrect URLs
- Verify all contact information
- Update 2025 dates

### v2.0.0 - Social Media Integration
- Add social media follower counts
- Include engagement metrics
- Track posting frequency
- Monitor growth trends

### v2.1.0 - Advanced Analytics
- Festival popularity scores
- Booking difficulty ratings
- Historical budget trends
- Artist routing optimization

### v3.0.0 - API Integration
- Real-time social media updates
- Automatic website monitoring
- Calendar synchronization
- Booking availability checker

## 🔍 Data Quality Standards

### Required Fields (Must Have)
- ID, Name, Location (city, country)
- Capacity range
- Budget range
- Website OR Facebook
- Last verified date

### Optional Fields (Nice to Have)
- Email contact
- Phone number
- Instagram/Twitter
- Recent acts
- Specific dates

### Verification Process
- Websites checked: Monthly
- Social media: Weekly (when added)
- Contact info: Quarterly
- Budget ranges: Annually

## 📝 Change Log Format

```markdown
## [1.0.0] - 2025-01-27
### Added
- Initial database with 105 festivals
- Netherlands (60), Belgium (15), Germany (20), France (10)

## [1.0.1] - 2025-MM-DD
### Fixed
- Corrected website URLs for...
### Updated
- New 2025 dates for...
```

## 🚀 Quick Start

### To Add a Festival
```json
{
  "id": "NL061",  // Next available Netherlands ID
  "name": "New Festival Name",
  // ... follow schema
}
```

### To Export Subset
Filter JSON by criteria, save as:
`tribute_festivals_v1.0.0_premium_tier_20250127.json`

### To Create New Version
1. Copy current version folder
2. Rename with new version and date
3. Update this README
4. Document changes in CHANGELOG

## 📊 Current Statistics

- **Total Festivals**: 105
- **Countries**: 4
- **Verified Websites**: 95
- **Email Contacts**: 68
- **Budget Ranges**: €3K to €25K+
- **Last Updated**: 2025-01-27

---

*Maintained for SCEX Software Tribute Band Booking Platform*