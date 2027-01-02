
import csv
import random
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]

URLHAUS_FILE = PROJECT_ROOT / "datasets" / "urls" / "urlhaus_recent.csv"
TRANCO_FILE = PROJECT_ROOT / "datasets" / "urls" / "tranco_top_domains.csv"
OUTPUT_FILE = PROJECT_ROOT / "datasets" / "urls" / "url_training_dataset.csv"

SAMPLE_SIZE = 10000
RANDOM_SEED = 42


def load_urlhaus_urls():
    malicious_urls = []

    with open(
        URLHAUS_FILE,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        def csv_lines():
            for line in file:
                stripped = line.strip()

                # URLhaus stores its CSV header as a comment.
                if stripped.startswith("# id,"):
                    yield stripped.lstrip("# ").strip() + "\n"

                # Skip other comments and blank lines.
                elif stripped and not stripped.startswith("#"):
                    yield line

        reader = csv.DictReader(csv_lines())

        for row in reader:
            url = (row.get("url") or "").strip()

            if url.startswith(("http://", "https://")):
                malicious_urls.append(url)

    return malicious_urls
def load_tranco_domains():
    domains = []

    with open(TRANCO_FILE, "r", encoding="utf-8", newline="") as file:
        reader = csv.reader(file)

        for row in reader:
            if len(row) < 2:
                continue

            domain = row[1].strip().lower()

            if domain and "." in domain:
                domains.append(domain)

    return domains

def prepare_dataset():
    if not URLHAUS_FILE.exists():
        raise FileNotFoundError(f"Missing dataset: {URLHAUS_FILE}")

    if not TRANCO_FILE.exists():
        raise FileNotFoundError(f"Missing dataset: {TRANCO_FILE}")

    random.seed(RANDOM_SEED)

    print("Reading URLhaus records...")
    malicious_urls = list(set(load_urlhaus_urls()))

    print("Reading Tranco domains...")
    benign_domains = list(set(load_tranco_domains()))

    malicious_sample = random.sample(
        malicious_urls,
        min(SAMPLE_SIZE, len(malicious_urls))
    )

    benign_sample = random.sample(
        benign_domains,
        min(SAMPLE_SIZE, len(benign_domains))
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["url", "label", "source"])

        for url in malicious_sample:
            writer.writerow([url, 1, "URLhaus malware indicator"])

        for domain in benign_sample:
            writer.writerow([
                f"https://{domain}/",
                0,
                "Tranco candidate benign domain"
            ])

    print("\nDataset preparation complete!")
    print(f"Malicious indicators: {len(malicious_sample)}")
    print(f"Candidate benign domains: {len(benign_sample)}")
    print(f"Total samples: {len(malicious_sample) + len(benign_sample)}")
    print(f"Saved at: {OUTPUT_FILE}")

if __name__ == "__main__":
    prepare_dataset()