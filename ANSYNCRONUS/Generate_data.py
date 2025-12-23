import asyncio
import aiohttp
import pandas as pd
from typing import List, Dict

# Configuration
WILAYAH_API_BASE = "https://wilayah.id/api"
OUTPUT_EXCEL = "input_kecamatan_jatim.xlsx"
MAX_CONCURRENT = 10


def print_separator():
    print("\n" + "-" * 60)


async def fetch_json(session: aiohttp.ClientSession, url: str, semaphore: asyncio.Semaphore) -> Dict:
    """Fetch JSON data from API endpoint"""
    async with semaphore:
        try:
            async with session.get(url, timeout=15) as resp:
                resp.raise_for_status()
                return await resp.json()
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return None


async def get_all_kecamatan_jatim() -> List[str]:
    print_separator()
    print("Fetching district list for East Java Province")
    print_separator()

    semaphore = asyncio.Semaphore(MAX_CONCURRENT)

    async with aiohttp.ClientSession() as session:

        # Step 1: Get all provinces
        print("\nRetrieving province list...")
        provinces_data = await fetch_json(session, f"{WILAYAH_API_BASE}/provinces.json", semaphore)
        provinces = provinces_data["data"]
        print(f"Found {len(provinces)} provinces")

        # Step 2: Find East Java
        jatim = next((p for p in provinces if "JAWA TIMUR" in p["name"].upper()), None)
        prov_code = jatim["code"]
        print(f"East Java province code: {prov_code}")

        # Step 3: Get regencies
        print("\nRetrieving regencies/cities in East Java...")
        regencies_data = await fetch_json(session, f"{WILAYAH_API_BASE}/regencies/{prov_code}.json", semaphore)
        regencies = regencies_data["data"]
        print(f"Found {len(regencies)} regencies/cities")

        # Step 4: Get all districts asynchronously
        print("\nFetching districts from each regency...")

        tasks = []
        for reg in regencies:
            url = f"{WILAYAH_API_BASE}/districts/{reg['code']}.json"
            tasks.append(fetch_json(session, url, semaphore))

        responses = await asyncio.gather(*tasks)

        # Collect district names
        district_names = []
        for idx, (reg, response) in enumerate(zip(regencies, responses), 1):
            if response and "data" in response:
                districts = response["data"]
                district_names.extend([d["name"] for d in districts])
                print(f"[{idx:2d}] {reg['name']:35s} - {len(districts):3d} districts")
            else:
                print(f"Error retrieving data for {reg['name']}")

        # Remove duplicates
        unique_districts = sorted(set(district_names))

        print_separator()
        print(f"Total unique districts: {len(unique_districts)}")
        print_separator()

        return unique_districts


async def main_async():
    print("\n" + "=" * 60)
    print("District Data Collector - East Java Province")
    print("=" * 60)

    kecamatan_list = await get_all_kecamatan_jatim()

    df = pd.DataFrame({"Kecamatan": kecamatan_list})

    print("\nSaving results to Excel file...")
    df.to_excel(OUTPUT_EXCEL, index=False)
    print(f"Output saved: {OUTPUT_EXCEL}")
    print("\nProcess completed successfully.\n")


def main():
    asyncio.run(main_async())


if __name__ == "__main__":
    main()