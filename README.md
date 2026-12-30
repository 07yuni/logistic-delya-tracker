# Logistics Delay Tracker

A beginner Python, SQLite, and Pandas project that tracks sample regional freight shipments and analyzes delivery delays.

## Features
- Creates and seeds a local SQLite database (`logistics.db`) with sample shipment records.
- Uses Pandas (`groupby`, `agg`, `fillna`, `value_counts`) to compute delay durations, route averages, and top delay causes.

## How to Run
```bash
pip install pandas
python tracker.py
```
