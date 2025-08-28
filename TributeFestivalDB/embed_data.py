#!/usr/bin/env python3
import json
import re

# Read the JSON data
with open('consolidated_venue_data.json', 'r', encoding='utf-8') as f:
    venue_data = json.load(f)

# Read the HTML file
with open('SHADCN_COMPLETE_TABLE.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

# Replace the fetch call with embedded data
# Find the loadVenueData function and replace it
old_function_start = """        // Load and initialize data
        async function loadVenueData() {
            try {
                const response = await fetch('./consolidated_venue_data.json');
                venueData = await response.json();"""

new_function_start = f"""        // Load and initialize data - Data embedded to avoid CORS issues
        async function loadVenueData() {{
            try {{
                venueData = {json.dumps(venue_data, ensure_ascii=False, indent=8)};"""

# Replace the function
html_content = html_content.replace(old_function_start, new_function_start)

# Write the new HTML file
with open('SHADCN_COMPLETE_TABLE_EMBEDDED.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"Created SHADCN_COMPLETE_TABLE_EMBEDDED.html with {len(venue_data)} venues embedded")