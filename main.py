import requests
from bs4 import BeautifulSoup

# Fetch the webpage content
url = "http://127.0.0.1:5500/baseball_stats.html"
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# Locate the table containing game statistics
stats_table = soup.find('table')

# Extract header names to map to dictionary keys
headers = [th.get_text(strip=True) for th in stats_table.find_all('th')]

# Extract each row of data and store as dictionary
data = []
for row in stats_table.find('tbody').find_all('tr'):
    cells = [td.get_text(strip=True) for td in row.find_all('td')]
    if len(cells) == len(headers):
        entry = dict(zip(headers, cells))
        data.append(entry)

# Print structured data for verification
for item in data:
    print(item)