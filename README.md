<div align="center">

# LinkedIn Number Scraper

**A Python-powered LinkedIn Number Scraper that runs an Apify Actor, collects the available results, and exports the returned dataset to a JSON file.**

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Apify](https://img.shields.io/badge/Powered%20by-Apify-00C4B3?logo=apify&logoColor=white)
![Output](https://img.shields.io/badge/Output-JSON-brightgreen)

</div>

## Overview

This project provides a Python interface for running the [bhansalisoft/linkedin-number-scraper](https://apify.com/bhansalisoft/linkedin-number-scraper) Apify Actor. The Actor searches for contact numbers using a keyword and related search settings. The wrapper waits for the run to finish, retrieves its dataset, and saves the returned records to JSON.

### Features

- Run the [bhansalisoft/linkedin-number-scraper](https://apify.com/bhansalisoft/linkedin-number-scraper) Apify Actor.
- Pass a search keyword and optional location.
- Configure social network, country calling code, and WhatsApp-number preference.
- Set the result limit and Apify Proxy option.
- Retrieve the Actor dataset and export records to a UTF-8 JSON file.

## Requirements

- Python 3.9 or later
- An Apify account
- An Apify API token
- Access to the `bhansalisoft/linkedin-number-scraper` Actor

## Installation

Clone this repository:

```bash
git clone https://github.com/anneapaa56/linkedin_number_scraper.git
cd linkedin_number_scraper
```

Install the dependency:

```bash
pip install -r requirements.txt
```

## Configure your Apify API token

Create an API token in your Apify account and set it as an environment variable. Do not commit your token to GitHub.

**Windows Command Prompt**

```cmd
set APIFY_API_TOKEN=YOUR_APIFY_API_TOKEN
```

**Windows PowerShell**

```powershell
$env:APIFY_API_TOKEN="YOUR_APIFY_API_TOKEN"
```

**Linux / macOS**

```bash
export APIFY_API_TOKEN="YOUR_APIFY_API_TOKEN"
```

## Usage

### Command-line usage

```bash
python linkedin_number_scraper.py --keyword "testkeyword"
```

Additional example:

```bash
python linkedin_number_scraper.py --keyword "software engineer" --location "Mumbai" --country 91 --whatsapp-number YES --limit 100 --output numbers.json
```

### Command-line parameters

| Parameter | Required | Default | Description |
|---|---:|---|---|
| `--keyword` | Yes | `—` | Search term passed as `Keyword`. |
| `--location` | No | `Empty` | Optional location passed as `location`. |
| `--social-network` | No | ``linkedin.com/`` | Value passed as `social_network`. |
| `--country` | No | ``91`` | Country calling code passed as `Country`. |
| `--whatsapp-number` | No | ``YES`` | Whether to search WhatsApp numbers; allowed values are `YES` or `NO`. |
| `--limit` | No | ``0`` | Maximum results; Actor input description says 0/blank means unlimited. |
| `--proxy` | No | `Off` | Sets `proxySettings.useApifyProxy` to true. |
| `--output` | No | `Generated filename` | JSON output path. |

## Use as a Python module

You can import the scraper class into another Python application:

```python
import os
from linkedin_number_scraper import LinkedInNumberScraper

scraper = LinkedInNumberScraper(os.environ["APIFY_API_TOKEN"])
result = scraper.scrape(
    keyword="testkeyword",
    location="",
    country="91",
    whatsapp_number="YES",
    limit="0",
    use_apify_proxy=False,
    output_file="numbers.json"
)
print(result["success"])
print(result["total_records"])
print(result["output_file"])
```

## Actor input

The Python wrapper sends the following input to the Apify Actor:

```json
{
    "Keyword": "testkeyword",
    "social_network": "linkedin.com/",
    "Country": "91",
    "WhatsApp_Number": "YES",
    "Limit": "0",
    "proxySettings": {
        "useApifyProxy": false
    }
}
```

The values are configurable through the scraper parameters. The Actor input schema requires `Keyword`, `social_network`, `Country`, and `WhatsApp_Number`. The published defaults include `linkedin.com/`, country code `91`, and WhatsApp search `YES`.

## JSON output

After the Actor finishes, the script downloads the dataset items and writes them to a JSON file.

Example structure (illustrative only; actual fields depend on the Actor's dataset):

```json
[
    {
        "phoneNumber": "+910000000000",
        "source": "Illustrative only; actual Actor dataset fields may differ."
    }
]
```

The output file preserves the records returned by the Actor. The script does not impose a fixed output schema or rename the Actor's fields.

## Return value

When called as a Python function, `scrape()` returns a dictionary with this structure:

```json
{
    "success": true,
    "run_id": "APIFY_RUN_ID",
    "run_status": "SUCCEEDED",
    "dataset_id": "APIFY_DATASET_ID",
    "dataset_url": "https://console.apify.com/storage/datasets/APIFY_DATASET_ID",
    "total_records": 1,
    "output_file": "/absolute/path/results.json",
    "data": []
}
```

- `success`: Whether the run completed successfully and the result file was written.
- `run_id`: Apify run identifier.
- `run_status`: Status returned by Apify.
- `dataset_id`: Apify default dataset identifier, if provided.
- `dataset_url`: Link to the dataset, if provided.
- `total_records`: Number of dataset records retrieved.
- `output_file`: Absolute path to the saved JSON file.
- `data`: Dataset records returned by the Actor.

## How it works

1. Read the Apify API token from the environment.
2. Build the Actor input using the supplied parameters.
3. Start the `bhansalisoft/linkedin-number-scraper` Actor and wait for it to finish.
4. Get the run's default dataset ID, if available.
5. Retrieve the dataset items.
6. Save all retrieved items to the requested JSON file.

## Troubleshooting

**Missing API token**

Make sure `APIFY_API_TOKEN` is set in the terminal or environment where the script is running.

**Actor run failed**

Check the Actor run in the [Apify Console](https://console.apify.com/) for its status, logs, and input validation errors.

**No dataset ID returned**

The script writes an empty JSON array if the run has no default dataset. Check the Actor run status and logs in Apify Console.

**Empty JSON output**

An empty array means no dataset items were returned. Verify the input parameters and review the Actor run logs.

**Permission or Actor access error**

Confirm that your Apify account can access the Actor and that your API token is valid.


## Responsible use

Use this tool only for lawful purposes and data you are authorized to access. Review LinkedIn's terms, Apify's terms, applicable privacy and data-protection laws, and your organization's data-handling requirements. Do not use the tool to access private data or bypass access controls. Protect personal data and credentials, including cookies, and use them only for permitted purposes.

## Apify Actor

This Python project uses:

[bhansalisoft/linkedin-number-scraper](https://apify.com/bhansalisoft/linkedin-number-scraper)

For Actor-specific input options, output fields, and usage limits, refer to the Actor page.

## License

Add the license that applies to this repository. If you choose the MIT License, include the full MIT License text in a `LICENSE` file.
