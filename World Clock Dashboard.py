from datetime import datetime
import pytz
from rich.console import Console
from rich.table import Table

console = Console()
cities_with_countries = {
    "Asia/Kolkata": "India",
    "Europe/London": "United Kingdom",
    "America/New_York": "United States",
    "Asia/Tokyo": "Japan",
    "America/Sao_Paulo": "Brazil",
    "Australia/Sydney": "Australia",
    "Africa/Cairo": "Egypt",
    "Europe/Paris": "France",
    "America/Mexico_City": "Mexico",
    "Asia/Dubai": "United Arab Emirates",
    "Europe/Berlin": "Germany",
    "Asia/Shanghai": "China",
    "Africa/Johannesburg": "South Africa",
    "America/Toronto": "Canada",
    "Europe/Rome": "Italy",
    "America/Los_Angeles": "United States",
    "Asia/Seoul": "South Korea",
    "Australia/Melbourne": "Australia",
    "Europe/Moscow": "Russia",
    "America/Buenos_Aires": "Argentina",
    "Asia/Singapore": "Singapore",
    "Europe/Madrid": "Spain",
    "America/Lima": "Peru",
    "Africa/Nairobi": "Kenya",
    "Asia/Bangkok": "Thailand",
    "Europe/Helsinki": "Finland",
    "America/Santiago": "Chile",
    "Asia/Riyadh": "Saudi Arabia",
    "America/Bogota": "Colombia",
    "Europe/Prague": "Czech Republic",
    "Pacific/Honolulu": "United States (Hawaii)",
    "Pacific/Auckland": "New Zealand",
    "Pacific/Fiji": "Fiji",
    "Australia/Perth": "Australia",
    "Pacific/Port_Moresby": "Papua New Guinea",
    "Pacific/Noumea": "New Caledonia",
}

table = Table(title="🌎 World Clock", style="cyan", show_header=True)
table.add_column("City", style="magenta", justify="center")
table.add_column("Country", style="yellow", justify="center")
table.add_column("Current Time", style="green", justify="center")

for city_tz, country in cities_with_countries.items():
    tz = pytz.timezone(city_tz)
    city_name = city_tz.split('/')[1].replace('_', ' ')
    current_time = datetime.now(tz).strftime('%H:%M:%S')
    table.add_row(city_name, country, current_time)

console.print(table)

input()