import requests

url = "https://www.flipkart.com/ayyiashi-hair-dye-shampoo-women-men-pack-2-black/p/itm297b539b1de83?pid=HRCHBURVXSFCQY5P"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"  #web agent header
}

response = requests.get(url, headers=headers)
html_content = response.text  
with open("page.html", "w", encoding="utf-8") as f:
    f.write(html_content)
  # this is the code for html code of the web page