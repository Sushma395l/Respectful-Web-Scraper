
import requests
import csv
import time
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin
from urllib.robotparser import RobotFileParser

# Website to scrape (public practice website)
URL = "https://books.toscrape.com/"

# Identify our scraper
HEADERS = {
    "User-Agent": "RespectfulLearningScraper/1.0 (Educational Project)"
}

# Check robots.txt rules


def check_robots(url):
    parsed_url = urlparse(url)
    robots_url = f"{parsed_url.scheme}://{parsed_url.netloc}/robots.txt"

    robot_parser = RobotFileParser()
    robot_parser.set_url(robots_url)

    try:
        robot_parser.read()
        allowed = robot_parser.can_fetch(HEADERS["User-Agent"], url)
        return allowed
    except Exception as error:
        print("Could not check robots.txt:", error)
        return False

# Collect website information


def scrape_website(url):
    if not check_robots(url):
        print("Scraping is not allowed or robots.txt could not be checked.")
        return

    try:
        print("Connecting to website...")

        response = requests.get(
            url,
            headers=HEADERS,
            timeout=15
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.get_text(strip=True) if soup.title else "No Title"

        headings = [
            heading.get_text(" ", strip=True)
            for heading in soup.find_all(["h1", "h2", "h3"])
        ]

        # Save information to CSV
        with open("scraped_data.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow(["Website URL", "Page Title", "Headings"])

            writer.writerow([
                url,
                title,
                " | ".join(headings)
            ])

        print("\nScraping completed successfully!")
        print("Website Title:", title)
        print("Headings:", headings)
        print("Data saved in scraped_data.csv")

    except requests.exceptions.RequestException as error:
        print("Website request failed:", error)

    except Exception as error:
        print("An error occurred:", error)


# Main program
if __name__ == "__main__":
    print("===== RESPECTFUL WEB SCRAPER =====")

    scrape_website(URL)

    # Wait before any next request
    time.sleep(2)

    print("\nThank you for using the web scraper!")
