# Python Concurrency Examples

A collection of practical Python concurrency implementations demonstrating asynchronous programming and multiprocessing techniques for real-world applications.

## Overview

This repository contains two independent projects showcasing different concurrency paradigms in Python:

1. **Async Weather Scraper** - Asynchronous I/O for concurrent API requests
2. **Multiprocess Word Counter** - CPU-bound parallel processing with multiprocessing

## Projects

### 1. Async Weather Scraper

Fetches real-time weather data for all districts in East Java Province using asynchronous HTTP requests.

**Features:**
- Concurrent API requests with `asyncio` and `aiohttp`
- Rate limiting with semaphores
- Progress tracking with `tqdm`
- Excel input/output support
- Error handling and retry logic

**Tech Stack:** `asyncio`, `aiohttp`, `pandas`, `python-dotenv`

**Location:** [`async-weather-scraper/`](async-weather-scraper/)

---

### 2. Multiprocess Word Counter

Analyzes text files to find the most frequent words using parallel processing for performance optimization.

**Features:**
- Parallel text processing with `multiprocessing`
- Performance comparison: Serial vs Parallel
- Automatic CPU core detection
- Text cleaning and normalization
- Top 20 word frequency analysis

**Tech Stack:** `multiprocessing`, `collections.Counter`, `re`

**Location:** [`multiprocess-word-counter/`](multiprocess-word-counter/)

## Repository Structure

```
python-concurrency-examples/
├── async-weather-scraper/
│   ├── main.py                    # Main weather scraper
│   ├── generate_data.py           # District data generator
│   ├── requirements.txt
│   ├── .env.example
│   ├── README.md
│   └── data/
│       └── input_kecamatan_jatim.xlsx
│
├── multiprocess-word-counter/
│   ├── word_counter.py            # Word frequency analyzer
│   ├── README.md
│   └── data.txt                   # Sample text file
│
├── .gitignore
└── README.md
```

## Quick Start

### Prerequisites

- Python 3.8+
- pip package manager

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/python-concurrency-examples.git
cd python-concurrency-examples
```

2. **Choose a project and follow its README:**
   - [Async Weather Scraper Setup](async-weather-scraper/README.md)
   - [Multiprocess Word Counter Setup](multiprocess-word-counter/README.md)

## Use Cases

### Async Weather Scraper
- Real-time data aggregation from APIs
- Web scraping at scale
- Concurrent database queries
- Microservice communication

### Multiprocess Word Counter
- Large text file processing
- Data analysis pipelines
- CPU-intensive computations
- Batch processing tasks

## Performance Highlights

**Async Weather Scraper:**
- Processes 600+ locations in ~30 seconds
- 10x faster than sequential requests
- Handles network I/O efficiently

**Multiprocess Word Counter:**
- Speedup scales with CPU cores
- 2-4x performance improvement on typical hardware
- Efficient for large text files (>1MB)

## Technologies Used

| Technology | Purpose |
|------------|---------|
| `asyncio` | Asynchronous I/O operations |
| `aiohttp` | Async HTTP client |
| `multiprocessing` | Parallel CPU processing |
| `pandas` | Data manipulation |
| `tqdm` | Progress bars |
| `python-dotenv` | Environment configuration |

## Learning Resources

- [Python asyncio Documentation](https://docs.python.org/3/library/asyncio.html)
- [Multiprocessing Guide](https://docs.python.org/3/library/multiprocessing.html)
- [Real Python - Async IO](https://realpython.com/async-io-python/)

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## License

This project is open source and available under the MIT License.

---

*Credit to Komputasi Paralel 2025 Tekkom UB Filkom*
