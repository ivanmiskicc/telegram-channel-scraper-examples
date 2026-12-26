import csv
import os
from apify_client import ApifyClient

token = os.environ.get("APIFY_TOKEN")
if not token:
    raise SystemExit("Set APIFY_TOKEN in your environment first.")

client = ApifyClient(token)

run = client.actor("miskic/telegram-channel-scraper").call(
    run_input={
        "channels": ["durov", "telegram"],
        "maxMessages": 30,
        "excludeForwarded": True,
    }
)

items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Fetched {len(items)} messages")

fields = [
    "date",
    "channelUsername",
    "channelSubscribersCount",
    "viewsCount",
    "viewsPerHour",
    "reactionsCount",
    "text",
    "url",
]

with open("messages.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(items)

print("Saved messages.csv")
