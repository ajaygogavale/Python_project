import requests
import time
from fake_useragent import UserAgent
from bs4 import BeautifulSoup

# Step 1: Fetch the web page
url = "https://www.bbc.com/news"


try:
    response = requests.get(url)
    response.raise_for_status()  # check for request errors'''
   
except requests.RequestException as e:
    print(f" Error fetching the website: {e}")
    exit()

# Step 2: Parse the HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Step 3: Find headlines
print(" BBC News Headlines:\n")

# BBC uses 'h3' tags for headlines, let's find them
headlines = soup.find_all("h3")


# Step 4: Print the headlines
count = 0
for headline in headlines:
    text = headline.get_text(strip=True)
    if text:  # only print if there's text
        count += 1
        print(f"{count}. {text}")

    if count >= 10:  # limiting to 10 headlines for simplicity
        break
