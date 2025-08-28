# Tribute Festival Database - Change Log

All notable changes to this database will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]
### Planned for v2.0.0
- Social media metrics (Facebook followers, Instagram followers)
- Engagement rates and posting frequency
- Festival popularity scores
- Booking difficulty ratings

---

## [1.0.0] - 2025-01-27
### Added
- Initial database creation with 105 festival entries
- Comprehensive coverage of Netherlands (60 festivals)
- Belgium secondary market (15 festivals)  
- Germany adjacent market (20 festivals)
- France tertiary market (10 festivals)
- Complete contact information for 95 festivals
- Budget ranges verified through ticket pricing analysis
- Structured JSON schema for data consistency
- Export formats: JSON, CSV, HTML, XLSX
- Proper version control and naming conventions
- Documentation for database maintenance

### Database Structure
- Unique ID system per country (NL001-NL060, BE001-BE015, etc.)
- Hierarchical organization by country and festival type
- Standardized budget ranges in EUR
- ISO date formatting throughout
- Venue capacity ranges
- Programming type classifications

### Data Categories
- Dedicated tribute festivals (100% tribute programming)
- Regional pop festivals (mixed programming)
- City festivals and feesten
- Indoor venues (year-round)
- Corporate and commercial events
- Holiday parks and resorts
- Kermis events
- Beach and summer festivals

### Verified Information
- 95 working websites confirmed
- 68 email contacts validated
- All budget ranges researched
- 2025 dates for majority of events
- Recent tribute acts documented

### Export Formats Created
- `tribute_festivals_v1.0.0.json` - Master database
- `tribute_festivals_database.csv` - Spreadsheet compatible
- `tribute_festivals_complete.html` - Full visual presentation
- `Tribute_Festivals_Clean.md` - Clean markdown version

### Documentation
- README with complete schema documentation
- Naming convention guidelines
- Version control procedures
- Data quality standards
- Update procedures

---

## Version History Guidelines

### Version Numbering
- **MAJOR.MINOR.PATCH**
- **MAJOR**: Breaking changes to schema
- **MINOR**: New fields added (backward compatible)
- **PATCH**: Data updates, corrections, additions

### Examples of Future Updates

#### Patch Release (1.0.1)
- Correcting website URLs
- Updating festival dates
- Fixing contact information
- Adding newly discovered festivals

#### Minor Release (1.1.0)
- Adding social media handles
- Including GPS coordinates
- Adding festival photos/logos
- New optional fields

#### Major Release (2.0.0)
- Restructuring data schema
- Adding social media metrics
- Implementing API connectivity
- Real-time data integration

---

## Contributing Guidelines

When updating the database:

1. **Document all changes** in this file
2. **Update version** according to semantic versioning
3. **Include date** in YYYY-MM-DD format
4. **List specific changes** under appropriate headers
5. **Verify data** before committing

### Change Categories
- **Added** - New festivals or features
- **Changed** - Updates to existing data
- **Deprecated** - Soon-to-be removed features
- **Removed** - Removed festivals or features
- **Fixed** - Bug fixes and corrections
- **Security** - Security-related changes

---

## Data Sources

### Primary Sources (v1.0.0)
- Festival official websites
- Facebook pages
- Municipal event calendars
- Industry booking agencies
- Tourism websites

### Verification Methods
- Direct website visits
- Social media confirmation
- Cross-referencing multiple sources
- Industry contact validation

---

## Contact

**Database Maintained By**: SCEX Software Development
**Initial Scrape Date**: 2025-01-27
**Purpose**: Tribute band booking optimization
**Target Market**: €5K-€15K+ festival circuit

---

## License

This database is proprietary to SCEX Software.
For licensing inquiries, contact the development team.

---

*Last Updated: 2025-01-27*