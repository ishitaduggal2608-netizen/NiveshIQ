
# NiveshIQ URL Detection Dataset

## 1. Tranco

File: `tranco_top_domains.csv`

Source: https://tranco-list.eu/

Contains ranked popular domains.

Important:
- These domains are candidate benign samples.
- Popularity does not prove that a domain is safe.
- The list must not be treated as verified ground truth.

## 2. URLhaus

File: `urlhaus_recent.csv`

Source: https://urlhaus.abuse.ch/

Contains URLs reported to URLhaus as malware distribution indicators.

API documentation:
https://urlhaus.abuse.ch/api/

Authentication:
An abuse.ch Auth-Key is required.

Important:
- URLhaus primarily focuses on malware distribution.
- Its labels do not represent every phishing or fraudulent website.
- A listed URL is a threat intelligence indicator, not proof that it remains malicious.
- URL status and date-added information should be retained.

## 3. Data handling

- Never visit downloaded URLs.
- Never download or execute malware payloads.
- Do not expose authentication keys.
- Keep raw datasets out of Git.
- Record dataset download dates.
- Remove duplicate URLs before model training.

## 4. Model limitations

Tranco domains are candidate benign examples, not guaranteed safe examples.

URLhaus entries represent malware-related indicators, not a complete phishing dataset.

Training and evaluation must account for these differences.