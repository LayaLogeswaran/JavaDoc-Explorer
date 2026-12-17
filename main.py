import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

base_url = "https://docs.oracle.com/javase/8/docs/api/"

# Fetch Oracle Java documentation overview
response = requests.get(base_url + "overview-summary.html")
soup = BeautifulSoup(response.text, "html.parser")

# Extract available packages
table = soup.find("table", class_="overviewSummary")

packages = {}

for link in table.find_all("a", href=True):

    name = link.get_text(strip=True)
    href = link["href"]

    if href.endswith("package-summary.html"):
        packages[name] = urljoin(base_url, href)

# Get user input
search_topic = input("Enter a Java package or class name: ").strip()

# --------------------------------
# PACKAGE SEARCH
# --------------------------------

if search_topic in packages:

    page_url = packages[search_topic]

    page_response = requests.get(page_url)
    page_soup = BeautifulSoup(page_response.text, "html.parser")

    description = page_soup.select_one(".block")

    print("\nPACKAGE:", search_topic)

    if description:
        print("\nEXPLANATION:")
        print(description.get_text(" ", strip=True))
    else:
        print("\nDescription not found.")

    print("\nDOCUMENTATION:", page_url)

# --------------------------------
# CLASS SEARCH
# --------------------------------

else:

    found = False

    for package_name, package_url in packages.items():

        package_response = requests.get(package_url)
        package_soup = BeautifulSoup(package_response.text, "html.parser")

        for link in package_soup.find_all("a", href=True):

            class_name = link.get_text(strip=True)

            if class_name == search_topic:

                class_url = urljoin(package_url, link["href"])

                class_response = requests.get(class_url)
                class_soup = BeautifulSoup(class_response.text, "html.parser")

                description = class_soup.select_one(".description .block")

                print("\nCLASS:", class_name)
                print("PACKAGE:", package_name)

                if description:
                    print("\nEXPLANATION:")
                    print(description.get_text(" ", strip=True))
                else:
                    print("\nDescription not found.")

                print("\nDOCUMENTATION:", class_url)

                found = True
                break

        if found:
            break

    if not found:
        print("\nPackage or class not found.")

