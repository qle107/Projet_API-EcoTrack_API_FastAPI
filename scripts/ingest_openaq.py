import asyncio
import httpx
from datetime import datetime

OPENAQ_API_KEY = "a3cfc4773fd3b4ad971effece04865ff2ab8346399d7c4bb6d7a56fa1c4282b7"
LOCATION_ID = 2178

async def fetch_location():
    url = f"https://api.openaq.org/v3/locations/{LOCATION_ID}"
    headers = {"X-API-Key": OPENAQ_API_KEY}
    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=headers)
        response.raise_for_status()
        return response.json()["results"]

# async def fetch_measurements():
#     url = "https://api.openaq.org/v3/measurements"
#     headers = {"X-API-Key": OPENAQ_API_KEY}
#     params = {"location_id": LOCATION_ID, "limit": 1000}  # limit up to 1000 results
#     async with httpx.AsyncClient() as client:
#         response = await client.get(url, headers=headers, params=params)
#         response.raise_for_status()
#         return response.json()["results"]

async def main():
    location = await fetch_location()
    print("Location info:", location)

    # measurements = await fetch_measurements()
    # print(f"Fetched {len(measurements)} measurements")
    # for m in measurements[:5]:  # print first 5 for sanity check
    #     print(m)

asyncio.run(main())
