import argparse
import json
import os
from datetime import datetime
from pathlib import Path

from apify_client import ApifyClient


class LinkedInNumberScraper:
    ACTOR_ID = "bhansalisoft/linkedin-number-scraper"

    def __init__(self, api_token):
        if not api_token:
            raise ValueError("Apify API token is required.")
        self.client = ApifyClient(api_token)

    def _run_and_export(self, run_input, output_file=None):
        print("Starting Apify Actor:", self.ACTOR_ID)
        run = self.client.actor(self.ACTOR_ID).call(run_input=run_input)

        if not run:
            raise RuntimeError("Apify Actor did not return a run.")

        status = run.get("status")
        run_id = run.get("id")
        if status and status != "SUCCEEDED":
            raise RuntimeError(
                "Apify run did not succeed. Run ID: {}; status: {}. "
                "Check the run logs in Apify Console.".format(run_id, status)
            )

        dataset_id = run.get("defaultDatasetId") or run.get("default_dataset_id")
        records = []
        if dataset_id:
            records = list(self.client.dataset(dataset_id).iterate_items())

        if not output_file:
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = "linkedin_numbers_" + stamp + ".json"

        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("w", encoding="utf-8") as json_file:
            json.dump(records, json_file, ensure_ascii=False, indent=4)

        result = {
            "success": True,
            "run_id": run_id,
            "run_status": status,
            "dataset_id": dataset_id,
            "dataset_url": (
                "https://console.apify.com/storage/datasets/" + dataset_id
                if dataset_id else None
            ),
            "total_records": len(records),
            "output_file": str(output_path.resolve()),
            "data": records,
        }

        if result["dataset_url"]:
            print("Dataset:", result["dataset_url"])
        else:
            print("This Actor run did not provide a default dataset.")
        print("Total records:", len(records))
        print("JSON saved:", result["output_file"])
        return result



    def scrape(
        self, keyword, location="", social_network="linkedin.com/",
        country="91", whatsapp_number="YES", limit="0",
        use_apify_proxy=False, output_file=None
    ):
        if not keyword:
            raise ValueError("keyword is required.")
        if whatsapp_number not in ("YES", "NO"):
            raise ValueError("whatsapp_number must be YES or NO.")

        run_input = {
            "Keyword": keyword,
            "social_network": social_network,
            "Country": str(country),
            "WhatsApp_Number": whatsapp_number,
            "Limit": str(limit),
            "proxySettings": {"useApifyProxy": bool(use_apify_proxy)},
        }
        if location:
            run_input["location"] = location

        return self._run_and_export(run_input, output_file)



def main():
    parser = argparse.ArgumentParser(
        description="Run the LinkedIn Number Scraper Actor and export its dataset to JSON."
    )

    parser.add_argument("--keyword", required=True, help="Search keyword.")
    parser.add_argument("--location", default="", help="Optional search location.")
    parser.add_argument("--social-network", default="linkedin.com/")
    parser.add_argument("--country", default="91", help="Country calling code (Actor default: 91).")
    parser.add_argument("--whatsapp-number", choices=["YES", "NO"], default="YES")
    parser.add_argument("--limit", default="0", help="Maximum results; 0 means unlimited per Actor input description.")
    parser.add_argument("--proxy", action="store_true", help="Enable Apify Proxy.")

    parser.add_argument("--output", default=None, help="JSON output file path.")
    args = parser.parse_args()

    token = os.getenv("APIFY_API_TOKEN")
    if not token:
        parser.error("Set the APIFY_API_TOKEN environment variable first.")

    scraper = LinkedInNumberScraper(token)
    result = scraper.scrape(

        keyword=args.keyword,
        location=args.location,
        social_network=args.social_network,
        country=args.country,
        whatsapp_number=args.whatsapp_number,
        limit=args.limit,
        use_apify_proxy=args.proxy,

        output_file=args.output,
    )
    summary = {
        key: result[key]
        for key in (
            "success", "run_id", "run_status", "dataset_id",
            "total_records", "output_file"
        )
    }
    print(json.dumps(summary, ensure_ascii=False, indent=4))


if __name__ == "__main__":
    main()
