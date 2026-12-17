
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://docs.oracle.com/javase/8/docs/api/"


def get_packages():

    response = requests.get(BASE_URL + "overview-summary.html")
    soup = BeautifulSoup(response.text, "html.parser")

    table = soup.find("table", class_="overviewSummary")

    packages = {}

    for link in table.find_all("a", href=True):

        name = link.get_text(strip=True)
        href = link["href"]

        if href.endswith("package-summary.html"):
            packages[name] = urljoin(BASE_URL, href)

    return packages


def search_package(package_name):

    packages = get_packages()

    if package_name not in packages:
        return None

    page_url = packages[package_name]

    response = requests.get(page_url)
    soup = BeautifulSoup(response.text, "html.parser")

    description = soup.select_one(".block")

    if description:
        return {
            "type": "PACKAGE",
            "name": package_name,
            "package": package_name,
            "explanation": description.get_text(" ", strip=True),
            "url": page_url
        }

    return None


def search_class(class_name):

    packages = get_packages()

    for package_name, package_url in packages.items():

        response = requests.get(package_url)
        soup = BeautifulSoup(response.text, "html.parser")

        for link in soup.find_all("a", href=True):

            if link.get_text(strip=True) == class_name:

                class_url = urljoin(package_url, link["href"])

                class_response = requests.get(class_url)
                class_soup = BeautifulSoup(class_response.text, "html.parser")

                description = class_soup.select_one(".description .block")

                return {
                    "type": "CLASS",
                    "name": class_name,
                    "package": package_name,
                    "explanation": description.get_text(" ", strip=True) if description else "Description not found.",
                    "url": class_url
                }

    return None
