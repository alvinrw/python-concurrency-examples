import os
import asyncio
from typing import List, Dict
import pandas as pd
import aiohttp
from tqdm.asyncio import tqdm
from dotenv import load_dotenv

load_dotenv()

# Configuration
API_KEY = os.getenv("API_KEY")
WEATHER_API_URL = "http://api.weatherapi.com/v1/current.json"

INPUT_EXCEL = "input_kecamatan_jatim.xlsx"
OUTPUT_EXCEL = "hasil_weather_jatim.xlsx"

MAX_CONCURRENT = 10
TIMEOUT = 10.0


def print_separator():
    print("\n" + "-" * 60)


def create_error_row(kecamatan_name: str, query: str, error_msg: str) -> Dict:
    """Create a row entry for failed requests"""
    return {
        "Kecamatan": kecamatan_name,
        "Query": query,
        "Lokasi_Teridentifikasi": "",
        "Negara": "",
        "Last_Update": "",
        "Suhu_C": None,
        "Kelembapan": None,
        "Kondisi_Cuaca": "",
        "Kecepatan_Angin_kph": None,
        "Arah_Angin": "",
        "Sinar_UV": None,
        "Error": error_msg
    }


async def fetch_weather(session: aiohttp.ClientSession, kecamatan_name: str, semaphore: asyncio.Semaphore) -> Dict:
    """
    Fetch weather data for a specific district
    """
    query = f"{kecamatan_name}, Jawa Timur"
    params = {"key": API_KEY, "q": query}
    
    async with semaphore:
        try:
            async with session.get(
                WEATHER_API_URL, 
                params=params, 
                timeout=aiohttp.ClientTimeout(total=TIMEOUT)
            ) as response:
                response.raise_for_status()
                data = await response.json()
                
                # Parse response
                loc = data.get("location", {})
                cur = data.get("current", {})
                cond = cur.get("condition") or {}
                
                return {
                    "Kecamatan": kecamatan_name,
                    "Query": query,
                    "Lokasi_Teridentifikasi": f'{loc.get("name", "")}, {loc.get("region", "")}',
                    "Negara": loc.get("country", ""),
                    "Last_Update": cur.get("last_updated", ""),
                    "Suhu_C": cur.get("temp_c", None),
                    "Kelembapan": cur.get("humidity", None),
                    "Kondisi_Cuaca": cond.get("text", ""),
                    "Kecepatan_Angin_kph": cur.get("wind_kph", None),
                    "Arah_Angin": cur.get("wind_dir", ""),
                    "Sinar_UV": cur.get("uv", None),
                    "Error": ""
                }
                
        except asyncio.TimeoutError:
            return create_error_row(kecamatan_name, query, "Request timeout")
        except aiohttp.ClientError as e:
            return create_error_row(kecamatan_name, query, f"Client error: {str(e)}")
        except Exception as e:
            return create_error_row(kecamatan_name, query, f"Unexpected error: {str(e)}")


async def fetch_all_weather(kecamatan_list: List[str]) -> List[Dict]:
    """
    Fetch weather data for all districts concurrently
    """
    print_separator()
    print("Retrieving Weather Data")
    print_separator()
    
    print(f"\nProcessing {len(kecamatan_list)} districts...")
    print(f"Max concurrent requests: {MAX_CONCURRENT}")
    print(f"Timeout per request: {TIMEOUT} seconds\n")
    
    # Limit concurrent requests
    semaphore = asyncio.Semaphore(MAX_CONCURRENT)
    
    # Setup aiohttp session
    connector = aiohttp.TCPConnector(limit=MAX_CONCURRENT, limit_per_host=MAX_CONCURRENT)
    timeout = aiohttp.ClientTimeout(total=TIMEOUT)
    
    async with aiohttp.ClientSession(connector=connector, timeout=timeout) as session:
        # Create all tasks
        tasks = [
            fetch_weather(session, kecamatan, semaphore)
            for kecamatan in kecamatan_list
        ]
        
        # Execute with progress bar
        results = []
        errors = 0
        
        with tqdm(total=len(tasks), desc="Fetching weather data", unit="loc") as pbar:
            for coro in asyncio.as_completed(tasks):
                result = await coro
                results.append(result)
                
                if result.get("Error"):
                    errors += 1
                
                pbar.set_postfix(errors=errors, success=len(results)-errors)
                pbar.update(1)
        
        return results


async def main_async():
    """Main async function"""
    
    print("\n" + "=" * 60)
    print("Weather Data Scraper - East Java Province")
    print("Reads from Excel -> Fetches Weather -> Saves to Excel")
    print("=" * 60)
    
    # Validate API Key
    if not API_KEY:
        print("\nERROR: API_KEY not found!")
        print("Create a .env file with the following content:")
        print("API_KEY=your_api_key_here")
        print("\nGet a free API key at: https://www.weatherapi.com/")
        return
    
    print(f"\nAPI Key detected: {API_KEY[:10]}...")
    
    try:
        # Step 1: Read input Excel file
        print_separator()
        print("Step 1: Reading Input File")
        print_separator()
        print(f"\nReading file: {INPUT_EXCEL}")
        
        if not os.path.exists(INPUT_EXCEL):
            print(f"\nERROR: File {INPUT_EXCEL} not found!")
            print("Run Program 1 first to generate the input file.")
            return
        
        df_input = pd.read_excel(INPUT_EXCEL)
        
        if "Kecamatan" not in df_input.columns:
            print("\nERROR: Column 'Kecamatan' not found in Excel file!")
            return
        
        kecamatan_list = df_input["Kecamatan"].tolist()
        print(f"Successfully loaded {len(kecamatan_list)} districts")
        
        # Step 2: Fetch weather data
        results = await fetch_all_weather(kecamatan_list)
        
        # Step 3: Save to Excel
        print_separator()
        print("Step 3: Saving Results")
        print_separator()
        print(f"\nSaving results to: {OUTPUT_EXCEL}")
        
        out_df = pd.DataFrame(results)
        out_df.to_excel(OUTPUT_EXCEL, index=False)
        
        # Summary
        errors = sum(1 for r in results if r.get("Error"))
        success = len(results) - errors
        
        print("\n" + "=" * 60)
        print("Summary")
        print("=" * 60)
        print(f"Successful requests: {success:4d} / {len(results)} ({success/len(results)*100:.1f}%)")
        print(f"Failed requests:     {errors:4d} / {len(results)} ({errors/len(results)*100:.1f}%)")
        print(f"Output file:         {OUTPUT_EXCEL}")
        print(f"Total columns:       {len(out_df.columns)}")
        print("=" * 60)
        
        if errors > 0:
            print(f"\nWarning: {errors} locations failed.")
            print("Check the 'Error' column in the Excel file for details.")
        
        print(f"\nProcess completed. Output saved to: {OUTPUT_EXCEL}\n")
        
    except Exception as e:
        print(f"\nERROR: {e}")
        raise


def main():
    """Entry point"""
    try:
        asyncio.run(main_async())
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user (Ctrl+C)")
    except Exception as e:
        print(f"\nProgram error: {e}")
        raise


if __name__ == "__main__":
    main()