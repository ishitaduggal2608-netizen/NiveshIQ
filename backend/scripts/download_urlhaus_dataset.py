
import csv
from pathlib import Path

import requests
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "datasets" / "urls"
OUTPUT_FILE = OUTPUT_DIR / "urlhaus_recent.csv"
TEMP_FILE = OUTPUT_DIR / "urlhaus_recent.csv.part"

URLHAUS_EXPORT_URL = (
    "https://urlhaus-api.abuse.ch/v2/files/exports/{}/recent.csv"
)

class URLHausSettings(BaseSettings):
    URLHAUS_AUTH_KEY: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

def download_urlhaus_dataset():
    settings = URLHausSettings()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    download_url = URLHAUS_EXPORT_URL.format(
        settings.URLHAUS_AUTH_KEY
    )

    print("Connecting to URLhaus...")
    print("Downloading recent malware URL dataset...")

    try:
        with requests.get(
            download_url,
            stream=True,
            timeout=(20, 180)
        ) as response:
            response.raise_for_status()

            with open(TEMP_FILE, "wb") as file:
                for chunk in response.iter_content(
                    chunk_size=1024 * 1024
                ):
                    if chunk:
                        file.write(chunk)

            # Inspect the downloaded response without exposing the key.
            with open(
                TEMP_FILE,
                "r",
                encoding="utf-8-sig",
                newline=""
            ) as file:
                first_lines = [
                    file.readline().strip()
                    for _ in range(20)
                ]

            header_found = any(
                line.lstrip("# ").lower().startswith("id,dateadded,url,")
                for line in first_lines
            )

            if not header_found:
                print("Unexpected response format.")
                print(
                    "Content-Type:",
                    response.headers.get("Content-Type")
                )
                print("First response lines:")
                for line in first_lines[:5]:
                    print(line[:200])

                raise ValueError(
                    "Expected URLhaus CSV header was not found."
                )

        TEMP_FILE.replace(OUTPUT_FILE)

        with open(
            OUTPUT_FILE,
            "r",
            encoding="utf-8-sig",
            newline=""
        ) as file:
            reader = csv.reader(file)
            record_count = sum(
                1 for row in reader
                if row and not row[0].startswith("#")
            )

        print("\nURLhaus dataset downloaded successfully!")
        print("Records:", record_count)
        print("Saved at:", OUTPUT_FILE)
        print(
            "File size:",
            f"{OUTPUT_FILE.stat().st_size / (1024 * 1024):.2f} MB"
        )

    except requests.RequestException:
        TEMP_FILE.unlink(missing_ok=True)
        raise RuntimeError(
            "URLhaus download failed. Check your connection and Auth-Key."
        ) from None

    except Exception:
        TEMP_FILE.unlink(missing_ok=True)
        raise

if __name__ == "__main__":
    download_urlhaus_dataset()