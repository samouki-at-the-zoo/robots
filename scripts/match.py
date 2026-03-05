import json
import os
import pprint as pp
import re
import unicodedata
from datetime import datetime

import pandas as pd

DATA_FILE = "article_content.json"
OUTPUT_DIR = "./out"
NEWSPAPER = "The Texas Tribune"


def slugify(text):
    text = str(text).lower()
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[\s]+", "-", text)
    text = re.sub(r"[^a-z0-9-]", "", text)
    text = text.strip("-")
    return text


to_year = lambda x: datetime.strptime(x[:19], "%Y-%m-%dT%H:%M:%S").year

to_labels = lambda x: {f"Label_{i + 1}": 1 if i in x else 0 for i in range(10)}


def process_classifications():
    with open(DATA_FILE, "r") as f:
        all_articles = json.load(f)

    article_map = {
        article["ID"]: {
            "Headline": article["Headline"],
            "Date": to_year(article["Datetime"]),
        }
        for article in all_articles
    }

    all_classifications = []
    for file in sorted(os.listdir(OUTPUT_DIR)):
        if file.startswith("batch_"):
            with open(f"{OUTPUT_DIR}/{file}", "r") as tmp:
                batch_classifications = json.load(tmp)
                if type(batch_classifications) == type([]):
                    all_classifications.extend(batch_classifications)

    processed_data = [
        {
            "ID": f"{slugify(NEWSPAPER)}_{a['ID']}",
            "Newspaper": NEWSPAPER,
            "Headline": article_map[a["ID"]]["Headline"],
            "Date": article_map[a["ID"]]["Date"],
            **to_labels(a["Classifications"]),
        }
        for a in all_classifications
    ]

    pd.DataFrame(processed_data).to_csv("output.csv", index=False)
