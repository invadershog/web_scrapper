import requests
from bs4 import BeautifulSoup

def scrape_links(url):
    """Scrapes all links from a given URL."""
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for HTTP errors
        soup = BeautifulSoup(response.text, 'html.parser')
        links = []
        for a_tag in soup.find_all('a', href=True):
            links.append(a_tag['href'])
        return links
    except requests.exceptions.RequestException as e:
        print(f"Error accessing {url}: {e}")
        return []

# Example usage
target_url = input("Enter something: ")
print("You entered:", target_url)
found_links = scrape_links(target_url)
if found_links:
    print(f"Found links on {target_url}:")
    for link in found_links:
        print(link)
