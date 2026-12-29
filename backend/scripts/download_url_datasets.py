from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile
from io import BytesIO


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "datasets" / "urls"

TRANCO_URL = "https://tranco-list.eu/top-1m.csv.zip"


def download_tranco():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "tranco_top_domains.csv"

    if output_file.exists():
        print("Tranco dataset already exists.")
        return

    print("Downloading Tranco domain list...")

    request = urlopen(TRANCO_URL, timeout=60)
    archive_data = request.read()

    with ZipFile(BytesIO(archive_data)) as archive:
        csv_files = [
            name for name in archive.namelist()
            if name.lower().endswith(".csv")
        ]

        if not csv_files:
            raise FileNotFoundError("CSV file not found in Tranco archive.")

        with archive.open(csv_files[0]) as source:
            output_file.write_bytes(source.read())

    print("Tranco dataset downloaded successfully.")
    print("Saved at:", output_file)


if __name__ == "__main__":
    download_tranco()