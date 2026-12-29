import requests


AMFI_NAV_URL = "https://portal.amfiindia.com/spages/NAVAll.txt"


def download_nav_data():
    response = requests.get(
        AMFI_NAV_URL,
        timeout=30
    )

    response.raise_for_status()

    return response.text
def parse_nav_data(raw_data: str):
    schemes = []

    lines = raw_data.splitlines()

    for line in lines:
        parts = line.strip().split(";")

        if len(parts) != 8:
            continue

        scheme_code = parts[0].strip()

        if not scheme_code.isdigit():
            continue

        try:
            nav = float(parts[6])
        except ValueError:
            continue

        scheme = {
            "scheme_code": scheme_code,
            "isin_growth": parts[1].strip(),
            "isin_reinvestment": parts[2].strip(),
            "scheme_name": parts[3].strip(),
            "plan": parts[4].strip(),
            "option": parts[5].strip(),
            "nav": nav,
            "date": parts[7].strip()
        }

        schemes.append(scheme)

    return schemes