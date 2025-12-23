# Weather Scraper - East Java Province

**Parallel Computing Course Project: Asynchronous Processing Implementation**

This project demonstrates asynchronous programming concepts by fetching real-time weather data for 600+ districts across East Java Province, Indonesia. The implementation showcases the performance benefits of concurrent I/O operations using Python's asyncio library.

---

## Project Overview

### Objectives
- Implement asynchronous HTTP requests using `asyncio` and `aiohttp`
- Process large-scale API calls efficiently with concurrent execution
- Compare synchronous vs asynchronous performance for I/O-bound operations
- Handle error cases and rate limiting in distributed requests

### Key Features
- Automatically fetches 600+ district names from administrative API
- Retrieves real-time weather data concurrently (10 simultaneous requests)
- Exports structured data to Excel with 11 columns
- Complete execution time: approximately 3-5 minutes for all districts

---

## Installation

### Requirements
```bash
pip install pandas openpyxl aiohttp requests tqdm python-dotenv
```

### API Key Setup
1. Register for free API key at https://www.weatherapi.com/
2. Create `.env` file in project directory:
```
API_KEY=your_api_key_here
```

---

## Usage

### Program 1: District Data Collection
Fetches all district names in East Java Province:
```bash
python program1_districts.py
```
**Output:** `input_kecamatan_jatim.xlsx`

### Program 2: Weather Data Scraper
Retrieves weather data for all districts asynchronously:
```bash
python program2_weather.py
```
**Output:** `hasil_weather_jatim.xlsx`

---

## Technical Implementation

### Architecture

The project consists of two main components:

**1. District Data Collector (Program 1)**
- Sequential API calls to retrieve administrative divisions
- Hierarchy: Province → Regencies → Districts
- Total: ~38 regencies, 600+ districts

**2. Weather Data Scraper (Program 2)**
- Asynchronous concurrent requests using `asyncio`
- Semaphore pattern for rate limiting
- Error handling and timeout management

### Asynchronous Processing Workflow

```
┌─────────────────────────────────────┐
│  Read District List from Excel      │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│  Create Async Tasks (600+ requests) │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│  Execute with Semaphore Limiter     │
│  (Max 10 concurrent connections)    │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│  Aggregate Results + Error Handling │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│  Export to Excel                    │
└─────────────────────────────────────┘
```

### Core Async Implementation

**Semaphore Pattern for Concurrency Control:**
```python
semaphore = asyncio.Semaphore(MAX_CONCURRENT)

async with semaphore:
    async with session.get(url, timeout=timeout) as response:
        data = await response.json()
```

**Task Management:**
```python
tasks = [fetch_weather(session, kecamatan, semaphore) 
         for kecamatan in kecamatan_list]

results = await asyncio.gather(*tasks)
```

### Performance Characteristics

| Method | Execution Time | Requests/Second |
|--------|----------------|-----------------|
| Synchronous | ~100 minutes | 1 req/s |
| Asynchronous (10 concurrent) | ~3-5 minutes | 30 req/s |

**Performance Gain:** Approximately 20-30x faster than sequential processing

---

## Data Output

### Excel Structure (11 Columns)

| Column | Description | Example |
|--------|-------------|---------|
| Kecamatan | District name (input) | Surabaya |
| Query | Search query used | Surabaya, Jawa Timur |
| Lokasi_Teridentifikasi | Geocoded location | Surabaya, East Java |
| Negara | Country | Indonesia |
| Last_Update | Data timestamp | 2024-11-18 14:30 |
| Suhu_C | Temperature (Celsius) | 32.0 |
| Kelembapan | Humidity (%) | 65 |
| Kondisi_Cuaca | Weather condition | Partly cloudy |
| Kecepatan_Angin_kph | Wind speed (km/h) | 15.5 |
| Arah_Angin | Wind direction | NE |
| Sinar_UV | UV index | 7.0 |
| Error | Error message (if any) | - |

---

## Configuration

Adjust performance parameters in the code:

```python
MAX_CONCURRENT = 10    # Concurrent request limit (5-20 recommended)
TIMEOUT = 10.0         # Request timeout in seconds
```

**Tuning Guidelines:**
- Fast internet: `MAX_CONCURRENT = 15-20`
- Slow connection: `MAX_CONCURRENT = 5`
- Frequent timeouts: increase `TIMEOUT = 15`

---

## Error Handling

The implementation includes comprehensive error handling:

- **Timeout errors**: Graceful degradation, continues processing
- **Network errors**: Logged with error message in output
- **Rate limiting**: Controlled by semaphore pattern
- **File conflicts**: Auto-generates timestamped filename if output file is locked

Example error handling:
```python
try:
    async with session.get(url, timeout=timeout) as response:
        data = await response.json()
except asyncio.TimeoutError:
    return create_error_row(name, query, "Request timeout")
except aiohttp.ClientError as e:
    return create_error_row(name, query, f"Client error: {str(e)}")
```

---

## Parallel Computing Concepts Demonstrated

### 1. **Asynchronous I/O**
Non-blocking operations allow the program to handle multiple requests without waiting for each to complete sequentially.

### 2. **Concurrency Control**
Semaphore limits simultaneous connections to prevent overwhelming the API server or local network resources.

### 3. **Event Loop Management**
Single-threaded event loop efficiently manages multiple I/O operations through cooperative multitasking.

### 4. **Resource Efficiency**
Async approach uses significantly less memory compared to thread-based concurrency (no thread overhead per request).

---

## Limitations

- Weather API free tier: 1 million calls/month
- Maximum 10 concurrent requests (configurable)
- Requires stable internet connection
- Some districts may have ambiguous geocoding results

---

## Project Structure

```
weather-scraper/
│
├── program1_districts.py          # District data collector
├── program2_weather.py            # Async weather scraper
├── .env                           # API key configuration
├── README.md                      # Documentation
│
├── input_kecamatan_jatim.xlsx    # Generated by Program 1
└── hasil_weather_jatim.xlsx      # Generated by Program 2
```

---

## Dependencies

```
pandas==2.1.4       # Data manipulation and Excel I/O
openpyxl==3.1.2     # Excel file format support
aiohttp==3.9.1      # Asynchronous HTTP client
requests==2.31.0    # Synchronous HTTP (for district API)
tqdm==4.66.1        # Progress bar visualization
python-dotenv==1.0.0  # Environment variable management
```

---

## APIs Used

- **Weather API**: https://www.weatherapi.com/ (free tier, 1M calls/month)
- **Indonesia Administrative API**: https://wilayah.id/ (free, no authentication required)

---
