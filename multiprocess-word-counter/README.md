# Multiprocess Word Counter

A performance comparison demonstration between serial and parallel text processing using Python's multiprocessing module.

## Project Overview

This program analyzes text files to find the most frequent words, implementing both serial and parallel processing methods to demonstrate the performance benefits of multiprocessing for CPU-bound tasks.

**Two Processing Methods:**

1. **Serial Method** – Processes the entire text using a single CPU core
2. **Parallel Method** – Splits the text into chunks and uses multiple CPU cores via `multiprocessing`

The execution times are compared to observe real-world performance improvements.

## Project Structure

```
multiprocess-word-counter/
│
├── word_counter.py     # Main word-counting program
├── data.txt            # Input text file for analysis
└── README.md           # Documentation
```

## How It Works

### 1. Text Cleaning

The program removes non-alphabetic characters and converts the text to lowercase.

### 2. Serial Counting

The program reads the entire text, splits it into words, and counts their frequency using Python's `Counter`.

### 3. Parallel Counting

* The text is split into multiple chunks based on the number of CPU cores.
* Each chunk is processed by a separate process using multiprocessing.
* The word frequencies from each process are combined into one final result.

## How to Run

1. Ensure `data.txt` is in the same folder as the Python script
2. Run the program:

```bash
python word_counter.py
```

3. The program will display:

* Top 20 most frequent words (serial & parallel)
* Execution time of each method
* Performance comparison (speedup & improvement percentage)

## Output Example

```
============================================================
PROGRAM PENGHITUNG FREKUENSI KATA
============================================================
File: data.txt
Jumlah CPU: 8
============================================================

20 Kata yang Paling Sering Muncul (Serial):
...

20 Kata yang Paling Sering Muncul (Paralel):
...

============================================================
PERBANDINGAN PERFORMA
============================================================
Waktu Serial:   0.532100 detik
Waktu Paralel:  0.210450 detik
Speedup:        2.53x lebih cepat
Peningkatan:    60.47% lebih cepat
============================================================
```

## Concepts Demonstrated

* Parallel processing
* CPU core utilization
* Workload splitting
* Performance benchmarking
* Text processing and cleaning

## Requirements

* Python 3.8 or higher
* Built-in modules: `multiprocessing`, `collections`, `re`

## Notes

- Parallel execution provides more benefits on larger datasets
- Small files may run slower in parallel due to multiprocessing overhead
- Performance gain scales with the number of available CPU cores
