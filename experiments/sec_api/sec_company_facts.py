import json
from pathlib import Path

import httpx

from app.main import load_config

config = load_config()
email = config.get("email").data

url = "https://data.sec.gov/api/xbrl/companyfacts/CIK0001652044.json"

headers = {"User-Agent": f"Project Atlas {email}"}

print(f"headers are {headers}")

response = httpx.get(
    url,
    headers=headers,
    timeout=10.0,
)

print(f"Email is {email}")

response.raise_for_status()
base_dir = Path(__file__).resolve().parent.parent.parent
store_sec_path = base_dir / "data" / "store_sec.json"


data = response.json()
with open(store_sec_path, "w", encoding="utf-8") as storesecpath:
    json.dump(data, storesecpath, indent=4)

print(type(data))
print(data.keys())
print(data["entityName"])
print(data["facts"].keys())
print(response.status_code)

revenue_keys = [key for key in data["facts"]["us-gaap"] if "Revenue" in key]

print(revenue_keys)

contract_revenue = data["facts"]["us-gaap"][
    "RevenueFromContractWithCustomerExcludingAssessedTax"
]

general_revenue = data["facts"]["us-gaap"]["Revenues"]
print(general_revenue.keys())

print("CONTRACT REVENUE")
print(contract_revenue["label"])
print(contract_revenue["description"])

print()

print("GENERAL REVENUE")
print(general_revenue["label"])
print(general_revenue["description"])
print("General Revenue Units Keys")
print(general_revenue["units"].keys())
print("General Revenue Units Keys USD")
revenue_records = general_revenue["units"]["USD"]

print(type(revenue_records))
print(len(revenue_records))
print(revenue_records[-1])


date_check = set()
revenue_dict = {}
full_fy_data = []

for record in revenue_records:
    if record["fp"] == "FY" and record["form"] == "10-K":
        full_fy_data.append(record)
        period = (record["start"], record["end"])
        if period in revenue_dict:
            if record["filed"] > revenue_dict[period]["filed"]:
                revenue_dict[period] = record
            else:
                continue

        else:
            revenue_dict[period] = record


sorted_revenue_dict = dict(sorted(revenue_dict.items()))


print("Printing full data")
for record_fullfy in full_fy_data:
    print(
        f"{'start date':<20} : {record_fullfy['start']}\n"
        f"{'end date':<20} : {record_fullfy['end']}\n"
        f"{'value':<20} : {record_fullfy['val']}\n"
        f"{'fy':<20} : {record_fullfy['fy']}\n"
        f"{'filed':<20} : {record_fullfy['filed']}\n\n"
    )


print("Printing only the latest filing data for a particular period \n")
for revenue_record in sorted_revenue_dict.values():
    print(
        f"{'start date':<20} : {revenue_record['start']}\n"
        f"{'end date':<20} : {revenue_record['end']}\n"
        f"{'value':<20} : {revenue_record['val']}\n"
        f"{'fy':<20} : {revenue_record['fy']}\n"
        f"{'filed':<20} : {revenue_record['filed']}\n\n"
    )


"""record["fp"] == "FY"
AND
record["form"] == "10-K" 
start
end
val
fy
filed"""
