import json


def parse_documents(input_file, output_file):
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read()

    documents = content.split("<<Start of Document>>")
    documents = [doc for doc in documents if doc.strip()]

    results = []

    for doc in documents:

        try:
            header_part = doc.split("<<Body>>")[0].strip()
            body_part = doc.split("<<Body>>")[1].split("<<Classification>>")[0].strip()
            classification_part = (
                doc.split("<<Classification>>")[1]
                .split("<<End of Document>>")[0]
                .strip()
            )

            document = {
                "headers": header_part,
                "body": body_part,
                "classification": classification_part,
            }

            results.append(document)
        except IndexError:
            print(f"Skipping malformed document: {doc[:100]}...")

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"Processed {len(results)} documents and saved to {output_file}")


if __name__ == "__main__":
    parse_documents("SanDiego4.txt", "san_diego.json")
