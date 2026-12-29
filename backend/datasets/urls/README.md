# URL Detection Dataset

## Phishing source
PhishTank:
https://phishtank.org/developer_info.php

Contains community-verified phishing URLs.

## Legitimate-domain candidate source
Tranco:
https://tranco-list.eu/

Contains ranked popular domains. These are candidates,
not guaranteed-safe websites.

## Labels
- 0 = legitimate-domain candidate
- 1 = verified phishing URL

## Limitations
The datasets have different collection methods.
Popular domains are not guaranteed safe.
Phishing URLs may become inactive over time.

All URLs are analysed as text. They are never opened
automatically by the training pipeline.