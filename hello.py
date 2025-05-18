import requests
from bs4 import BeautifulSoup


def fetch_and_save_html(url_path, output_filename):

    url = f"https://tucson.com{url_path}"

    try:
        response = requests.get(url)
        response.raise_for_status()

        with open(output_filename, "w", encoding="utf-8") as file:
            file.write(response.text)

        print(f"Successfully saved HTML from {url} to {output_filename}")

        # return BeautifulSoup(response.text, "html.parser")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return None


if __name__ == "__main__":

    example_url = "/news/national/article_64fb10bf-11e9-5461-b3cd-5b91d41cc806.html"

    soup = fetch_and_save_html(example_url, "article_example.html")
