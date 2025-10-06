import requests   
from bs4 import BeautifulSoup

url = "https://www.flipkart.com/ayyiashi-hair-dye-shampoo-women-men-pack-2-black/p/itm297b539b1de83?pid=HRCHBURVXSFCQY5P"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"  
}

r = requests.get(url, headers=headers)
soup = BeautifulSoup(r.text, "html.parser")

title = soup.find("span", {"class": "VU-ZEz"})   
price = soup.find("div", {"class": "Nx9bqj CxhGGd"}) 
rating = soup.find("div", {"class": "ipqd2A"})   

print("Title:", title.text if title else "Not found")
print("Price:", price.text if price else "Not found")
print("Rating:", rating.text if rating else "Not found")




