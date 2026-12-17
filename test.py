
import requests
from bs4 import BeautifulSoup

url = "https://docs.oracle.com/javase/8/docs/api/java/util/package-summary.html"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

for link in soup.find_all("a", href=True):

    name = link.get_text(strip=True)

    if "ArrayList" in name:
        print("CLASS NAME:", name)
        print("LINK:", link["href"])
