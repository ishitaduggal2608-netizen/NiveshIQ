
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile
from io import BytesIO


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET_DIR = PROJECT_ROOT / "datasets" / "messages"

DATASET_URL = (
    "https://archive.ics.uci.edu/static/public/228/"
    "sms+spam+collection.zip"
)

OUTPUT_FILE = DATASET_DIR / "SMSSpamCollection.tsv"


def download_dataset():
    DATASET_DIR.mkdir(parents=True, exist_ok=True)

    if OUTPUT_FILE.exists():
        print("Dataset already exists. Skipping download.")
        return

    print("Downloading UCI SMS Spam Collection...")

    with urlopen(DATASET_URL, timeout=60) as response:
        archive_data = response.read()

    with ZipFile(BytesIO(archive_data)) as archive:
        matching_files = [
            name for name in archive.namelist()
            if Path(name).name == "SMSSpamCollection"
        ]

        if not matching_files:
            raise FileNotFoundError(
                "SMSSpamCollection not found in downloaded archive."
            )

        with archive.open(matching_files[0]) as source:
            dataset_content = source.read()

    OUTPUT_FILE.write_bytes(dataset_content)

    print("Dataset downloaded successfully!")
    print(f"Saved at: {OUTPUT_FILE}")


if __name__ == "__main__":
    download_dataset()
