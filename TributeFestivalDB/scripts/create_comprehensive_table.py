#!/usr/bin/env python3
"""
Create comprehensive HTML table with all 90 Dutch venues plus selected international venues
"""

import json
from datetime import datetime
import html

def load_dutch_venues():
    """Load all 90 Dutch venues from enhanced database"""
    with open('enhanced_dutch_venues_database.json', 'r') as f:
        data = json.load(f)
    return data['venues']

def load_international_venues():
    """Load and process international venues from ticketmaster discoveries"""
    with open('ticketmaster_discoveries_20250828_194725.json', 'r') as f:
        events = json.load(f)
    
    # Group by unique venue
    venues = {}
    for event in events:
        venue_key = f"{event.get('venue', 'Unknown')}|{event.get('city', 'Unknown')}|{event.get('country', 'Unknown')}"
        if venue_key not in venues:
            venues[venue_key] = {
                'name': event.get('venue', 'Unknown'),
                'city': event.get('city', 'Unknown'),
                'country': event.get('country', 'Unknown'),
                'events': []
            }
        venues[venue_key]['events'].append({
            'name': event.get('name', 'Unknown'),
            'date': event.get('date', 'Unknown'),
            'url': event.get('url', '')
        })
    
    return list(venues.values())

def format_budget(budget):
    """Format budget information"""
    if not budget:
        return "Unknown", "unknown"
    
    min_val = budget.get('min_eur', 0)
    max_val = budget.get('max_eur', 0)
    tier = budget.get('tier', 'unknown')
    
    if min_val and max_val:
        return f"€{min_val:,} - €{max_val:,}", tier
    elif min_val:
        return f"€{min_val:,}+", tier
    else:
        return "Unknown", "unknown"

def format_capacity(capacity):
    """Format capacity information"""
    if not capacity:
        return "Unknown"
    
    min_val = capacity.get('min', 0)
    max_val = capacity.get('max', 0)
    
    if min_val and max_val:
        return f"{min_val:,} - {max_val:,}"
    elif min_val:
        return f"{min_val:,}+"
    elif max_val:
        return f"Up to {max_val:,}"
    else:
        return "Unknown"

def get_country_flag(country):
    """Get emoji flag for country"""
    flags = {
        'Netherlands': '🇳🇱',
        'United Kingdom': '🇬🇧',
        'Belgium': '🇧🇪'
    }
    return flags.get(country, '🌍')

def get_tier_badge(tier):
    """Get badge for budget tier"""
    badges = {
        'premium': '<span class="tier-badge premium">Premium</span>',
        'high': '<span class="tier-badge high">High</span>',
        'medium': '<span class="tier-badge medium">Medium</span>',
        'budget': '<span class="tier-badge budget">Budget</span>',
        'unknown': '<span class="tier-badge unknown">Unknown</span>'
    }
    return badges.get(tier, badges['unknown'])

def create_html_table():
    """Create the comprehensive HTML table"""
    
    # Load data
    dutch_venues = load_dutch_venues()
    international_venues = load_international_venues()
    
    print(f"Loaded {len(dutch_venues)} Dutch venues")
    print(f"Loaded {len(international_venues)} international venues")
    
    total_venues = len(dutch_venues) + len(international_venues)
    
    html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Final Comprehensive Tribute Festival Database - All {total_venues} Venues</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #0f0f23 0%, #1a1a2e 50%, #16213e 100%);
            color: #e2e8f0;
            line-height: 1.4;
            min-height: 100vh;
        }}

        .container {{
            max-width: 100%;
            margin: 0 auto;
            padding: 20px;
        }}

        .header {{
            background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
            border-radius: 12px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
            border: 1px solid #334155;
            text-align: center;
        }}

        .header h1 {{
            color: #f1f5f9;
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 10px;
            background: linear-gradient(135deg, #60a5fa, #34d399);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }}

        .subtitle {{
            color: #94a3b8;
            font-size: 1.1rem;
            margin-bottom: 15px;
        }}

        .stats {{
            display: flex;
            justify-content: center;
            gap: 40px;
            flex-wrap: wrap;
        }}

        .stat {{
            text-align: center;
        }}

        .stat-number {{
            font-size: 1.8rem;
            font-weight: 700;
            color: #3b82f6;
        }}

        .stat-label {{
            font-size: 0.9rem;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}

        .controls {{
            background: rgba(30, 41, 59, 0.8);
            border-radius: 8px;
            padding: 20px;
            margin-bottom: 20px;
            display: flex;
            gap: 15px;
            align-items: center;
            flex-wrap: wrap;
        }}

        .search-box, .filter-select {{
            padding: 10px 15px;
            border: 1px solid #475569;
            border-radius: 6px;
            background: rgba(51, 65, 85, 0.8);
            color: #e2e8f0;
            font-size: 14px;
        }}

        .search-box {{
            min-width: 300px;
            flex: 1;
        }}

        .search-box:focus, .filter-select:focus {{
            outline: none;
            border-color: #3b82f6;
            box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
        }}

        .results-info {{
            background: rgba(30, 41, 59, 0.6);
            padding: 12px 20px;
            border-radius: 6px;
            margin-bottom: 20px;
            text-align: center;
            font-weight: 500;
        }}

        .table-container {{
            background: rgba(30, 41, 59, 0.8);
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
        }}

        thead {{
            background: linear-gradient(135deg, #1e293b, #334155);
        }}

        th {{
            padding: 15px 12px;
            text-align: left;
            font-weight: 600;
            color: #f1f5f9;
            border-bottom: 2px solid #475569;
            position: sticky;
            top: 0;
            background: linear-gradient(135deg, #1e293b, #334155);
            z-index: 10;
        }}

        th:hover {{
            background: linear-gradient(135deg, #374151, #475569);
            cursor: pointer;
        }}

        td {{
            padding: 12px;
            border-bottom: 1px solid rgba(71, 85, 105, 0.3);
            vertical-align: top;
        }}

        tr:hover {{
            background: rgba(59, 130, 246, 0.1);
        }}

        .venue-name {{
            font-weight: 600;
            color: #60a5fa;
            margin-bottom: 4px;
        }}

        .venue-type {{
            font-size: 0.85rem;
            color: #94a3b8;
            font-style: italic;
        }}

        .location {{
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .country-flag {{
            font-size: 1.2rem;
        }}

        .location-text {{
            display: flex;
            flex-direction: column;
            gap: 2px;
        }}

        .city {{
            font-weight: 500;
        }}

        .province {{
            font-size: 0.85rem;
            color: #94a3b8;
        }}

        .tier-badge {{
            display: inline-block;
            padding: 4px 8px;
            border-radius: 12px;
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}

        .tier-badge.premium {{
            background: linear-gradient(45deg, #dc2626, #ef4444);
            color: white;
        }}

        .tier-badge.high {{
            background: linear-gradient(45deg, #ea580c, #f97316);
            color: white;
        }}

        .tier-badge.medium {{
            background: linear-gradient(45deg, #ca8a04, #eab308);
            color: white;
        }}

        .tier-badge.budget {{
            background: linear-gradient(45deg, #16a34a, #22c55e);
            color: white;
        }}

        .tier-badge.unknown {{
            background: rgba(71, 85, 105, 0.8);
            color: #94a3b8;
        }}

        .programming {{
            font-size: 0.9rem;
        }}

        .programming-type {{
            color: #34d399;
            font-weight: 500;
            margin-bottom: 4px;
        }}

        .programming-frequency {{
            color: #94a3b8;
            font-size: 0.8rem;
        }}

        .contact {{
            font-size: 0.85rem;
        }}

        .contact a {{
            color: #60a5fa;
            text-decoration: none;
        }}

        .contact a:hover {{
            text-decoration: underline;
        }}

        .notes {{
            font-size: 0.85rem;
            color: #94a3b8;
            font-style: italic;
            max-width: 200px;
        }}

        .no-results {{
            text-align: center;
            padding: 40px;
            color: #94a3b8;
            font-style: italic;
        }}

        @media (max-width: 768px) {{
            .container {{
                padding: 10px;
            }}
            
            .header h1 {{
                font-size: 1.8rem;
            }}
            
            .controls {{
                flex-direction: column;
                align-items: stretch;
            }}
            
            .search-box {{
                min-width: auto;
            }}
            
            th, td {{
                padding: 8px;
                font-size: 0.9rem;
            }}
        }}

        .hidden {{
            display: none;
        }}

        .events-list {{
            max-height: 100px;
            overflow-y: auto;
        }}

        .event-item {{
            margin-bottom: 4px;
            padding: 2px 0;
            border-bottom: 1px solid rgba(71, 85, 105, 0.2);
        }}

        .event-name {{
            font-size: 0.8rem;
            font-weight: 500;
            color: #60a5fa;
        }}

        .event-date {{
            font-size: 0.75rem;
            color: #94a3b8;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Final Comprehensive Tribute Festival Database</h1>
            <div class="subtitle">Complete collection of {total_venues} tribute band venues worldwide</div>
            <div class="stats">
                <div class="stat">
                    <div class="stat-number" id="total-venues">{total_venues}</div>
                    <div class="stat-label">Total Venues</div>
                </div>
                <div class="stat">
                    <div class="stat-number">{len(dutch_venues)}</div>
                    <div class="stat-label">Netherlands</div>
                </div>
                <div class="stat">
                    <div class="stat-number">{len(international_venues)}</div>
                    <div class="stat-label">International</div>
                </div>
                <div class="stat">
                    <div class="stat-number">€700 - €25k</div>
                    <div class="stat-label">Budget Range</div>
                </div>
            </div>
        </div>

        <div class="controls">
            <input type="text" class="search-box" id="searchBox" placeholder="Search venues, cities, programming..." />
            <select class="filter-select" id="countryFilter">
                <option value="">All Countries</option>
                <option value="Netherlands">🇳🇱 Netherlands</option>
                <option value="United Kingdom">🇬🇧 United Kingdom</option>
                <option value="Belgium">🇧🇪 Belgium</option>
            </select>
            <select class="filter-select" id="tierFilter">
                <option value="">All Budget Tiers</option>
                <option value="premium">Premium (€15k+)</option>
                <option value="high">High (€8k-15k)</option>
                <option value="medium">Medium (€3k-8k)</option>
                <option value="budget">Budget (<€3k)</option>
            </select>
        </div>

        <div class="results-info" id="resultsInfo">
            Showing all {total_venues} venues
        </div>

        <div class="table-container">
            <table id="venueTable">
                <thead>
                    <tr>
                        <th onclick="sortTable(0)">Venue</th>
                        <th onclick="sortTable(1)">Location</th>
                        <th onclick="sortTable(2)">Budget</th>
                        <th onclick="sortTable(3)">Capacity</th>
                        <th onclick="sortTable(4)">Programming</th>
                        <th onclick="sortTable(5)">Contact</th>
                        <th onclick="sortTable(6)">Notes</th>
                    </tr>
                </thead>
                <tbody id="venueTableBody">'''

    # Add Dutch venues
    for venue in dutch_venues:
        location = venue.get('location', {})
        budget_str, tier = format_budget(venue.get('budget'))
        capacity_str = format_capacity(venue.get('capacity'))
        programming = venue.get('programming', {})
        contact = venue.get('contact', {})
        
        venue_name = html.escape(venue.get('name', 'Unknown'))
        venue_type = html.escape(location.get('venue_type', ''))
        city = html.escape(location.get('city', 'Unknown'))
        province = html.escape(location.get('province', ''))
        country = html.escape(location.get('country', 'Netherlands'))
        
        programming_type = html.escape(programming.get('type', 'Unknown'))
        programming_freq = html.escape(programming.get('frequency', ''))
        
        contact_website = contact.get('website', '')
        contact_email = contact.get('email', '')
        
        notes = html.escape(venue.get('booking_notes', ''))
        
        html_content += f'''
                    <tr data-country="{country}" data-tier="{tier}">
                        <td>
                            <div class="venue-name">{venue_name}</div>
                            <div class="venue-type">{venue_type}</div>
                        </td>
                        <td>
                            <div class="location">
                                <span class="country-flag">{get_country_flag(country)}</span>
                                <div class="location-text">
                                    <div class="city">{city}</div>
                                    <div class="province">{province}</div>
                                </div>
                            </div>
                        </td>
                        <td>
                            <div>{budget_str}</div>
                            {get_tier_badge(tier)}
                        </td>
                        <td>{capacity_str}</td>
                        <td>
                            <div class="programming">
                                <div class="programming-type">{programming_type}</div>
                                <div class="programming-frequency">{programming_freq}</div>
                            </div>
                        </td>
                        <td class="contact">'''
        
        if contact_website:
            html_content += f'<a href="http://{contact_website}" target="_blank">{contact_website}</a><br>'
        if contact_email:
            html_content += f'<a href="mailto:{contact_email}">{contact_email}</a>'
        
        html_content += f'''
                        </td>
                        <td class="notes">{notes}</td>
                    </tr>'''

    # Add international venues
    for venue in international_venues:
        venue_name = html.escape(venue['name'])
        city = html.escape(venue['city'])
        country = html.escape(venue['country'])
        
        # Create events list for programming column
        events_html = '<div class="events-list">'
        for event in venue['events'][:3]:  # Show max 3 events
            event_name = html.escape(event['name'])
            event_date = event['date']
            events_html += f'''
                <div class="event-item">
                    <div class="event-name">{event_name}</div>
                    <div class="event-date">{event_date}</div>
                </div>'''
        if len(venue['events']) > 3:
            events_html += f'<div class="event-item">... and {len(venue["events"]) - 3} more events</div>'
        events_html += '</div>'
        
        html_content += f'''
                    <tr data-country="{country}" data-tier="unknown">
                        <td>
                            <div class="venue-name">{venue_name}</div>
                            <div class="venue-type">Theatre/Venue</div>
                        </td>
                        <td>
                            <div class="location">
                                <span class="country-flag">{get_country_flag(country)}</span>
                                <div class="location-text">
                                    <div class="city">{city}</div>
                                </div>
                            </div>
                        </td>
                        <td>
                            <div>Unknown</div>
                            {get_tier_badge("unknown")}
                        </td>
                        <td>Unknown</td>
                        <td>
                            <div class="programming">
                                <div class="programming-type">Tribute Shows</div>
                                {events_html}
                            </div>
                        </td>
                        <td class="contact">
                            <a href="{venue['events'][0].get('url', '')}" target="_blank">Ticketmaster</a>
                        </td>
                        <td class="notes">Discovered from Ticketmaster events</td>
                    </tr>'''

    # Close HTML and add JavaScript
    html_content += f'''
                </tbody>
            </table>
        </div>
    </div>

    <script>
        let currentSortColumn = -1;
        let sortAscending = true;

        // Search and filter functionality
        const searchBox = document.getElementById('searchBox');
        const countryFilter = document.getElementById('countryFilter');
        const tierFilter = document.getElementById('tierFilter');
        const tableBody = document.getElementById('venueTableBody');
        const resultsInfo = document.getElementById('resultsInfo');

        function filterTable() {{
            const searchTerm = searchBox.value.toLowerCase();
            const selectedCountry = countryFilter.value;
            const selectedTier = tierFilter.value;
            const rows = tableBody.getElementsByTagName('tr');
            
            let visibleCount = 0;
            let dutchCount = 0;
            let internationalCount = 0;

            for (let row of rows) {{
                const text = row.textContent.toLowerCase();
                const country = row.getAttribute('data-country');
                const tier = row.getAttribute('data-tier');
                
                const matchesSearch = text.includes(searchTerm);
                const matchesCountry = !selectedCountry || country === selectedCountry;
                const matchesTier = !selectedTier || tier === selectedTier;
                
                if (matchesSearch && matchesCountry && matchesTier) {{
                    row.style.display = '';
                    visibleCount++;
                    if (country === 'Netherlands') {{
                        dutchCount++;
                    }} else {{
                        internationalCount++;
                    }}
                }} else {{
                    row.style.display = 'none';
                }}
            }}
            
            resultsInfo.textContent = `Showing ${{visibleCount}} venues (${{dutchCount}} Dutch, ${{internationalCount}} International)`;
        }}

        searchBox.addEventListener('input', filterTable);
        countryFilter.addEventListener('change', filterTable);
        tierFilter.addEventListener('change', filterTable);

        // Sorting functionality
        function sortTable(columnIndex) {{
            const table = document.getElementById('venueTable');
            const rows = Array.from(tableBody.getElementsByTagName('tr'));
            
            if (currentSortColumn === columnIndex) {{
                sortAscending = !sortAscending;
            }} else {{
                sortAscending = true;
                currentSortColumn = columnIndex;
            }}

            rows.sort((a, b) => {{
                const aText = a.getElementsByTagName('td')[columnIndex].textContent.trim();
                const bText = b.getElementsByTagName('td')[columnIndex].textContent.trim();
                
                let result;
                if (columnIndex === 2) {{ // Budget column
                    const aNum = extractNumber(aText);
                    const bNum = extractNumber(bText);
                    result = aNum - bNum;
                }} else if (columnIndex === 3) {{ // Capacity column
                    const aNum = extractNumber(aText);
                    const bNum = extractNumber(bText);
                    result = aNum - bNum;
                }} else {{
                    result = aText.localeCompare(bText);
                }}
                
                return sortAscending ? result : -result;
            }});

            // Clear and re-append sorted rows
            while (tableBody.firstChild) {{
                tableBody.removeChild(tableBody.firstChild);
            }}
            
            rows.forEach(row => tableBody.appendChild(row));
        }}

        function extractNumber(text) {{
            const matches = text.match(/[\\d,]+/);
            return matches ? parseInt(matches[0].replace(/,/g, '')) : 0;
        }}

        // Initialize
        filterTable();
    </script>
</body>
</html>'''

    return html_content

if __name__ == "__main__":
    html_content = create_html_table()
    
    # Write to file
    output_file = "../FINAL_COMPREHENSIVE_TABLE.html"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ Comprehensive HTML table created: {output_file}")
    print("📊 Contains all 90 Dutch venues plus international venues")
    print("🔍 Full search and filter functionality included")
    print("🎨 Professional dark theme with country flags and tier badges")