import requests
from bs4 import BeautifulSoup

jobs = []

def scrape_jobs():
    jobs.clear()

    url = "https://realpython.github.io/fake-jobs/"
    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    cards = soup.find_all("div", class_="card-content")

    for index, card in enumerate(cards):
        title = card.find("h2").text.strip()

        jobs.append({
            "id": index,
            "title": title,
            "link": url
        })

    return jobs