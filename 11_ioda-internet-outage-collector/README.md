# IODA Regional Internet Connectivity & Outage Signal Collector

A resilient Python data-collection pipeline for harvesting provincial-level internet connectivity telemetry from Georgia Tech's **IODA (Internet Outage Detection and Analysis)** v2 API.

## Overview

Analyzing regional internet disruptions requires clean, multi-signal time-series datasets. This utility queries IODA's public API across all **31 provinces of Iran** and exports unified UTC-indexed CSV records covering three independent measurement sources.

## Collected Signals

- **`bgp`**: Border Gateway Protocol routing visibility (visible /24 prefixes).
- **`ping-slash24`**: Active probing reachability across /24 address blocks.
- **`ping-slash24-latency`**: Active probing round-trip latency telemetry.

## Engineering Features

- **Automatic Endpoint Failover**: Probes official IODA v2 API endpoints and selects the active host automatically.
- **Rate-Limit Backoff & Retries**: Handles HTTP 429 responses with progressive sleep backoff and network exception retries.
- **Incremental CSV Appending**: Streams each province batch directly to disk (`utf-8-sig`) to keep memory footprint low and preserve progress across long extraction windows.
- **Modular CLI & Notebook Interface**: Run directly from the terminal via `collect_ioda.py` or interactively inside `ioda_collector.ipynb`.

## Repository Structure

```text
.
├── collect_ioda.py        # Standalone extraction script and reusable functions
├── ioda_collector.ipynb   # Interactive runner and basic dataset verification
└── requirements.txt       # Python dependencies
```

## Quick Start

```bash
pip install -r requirements.txt
python collect_ioda.py
```

Or adjust `START_DATE`, `END_DATE`, and `OUTPUT_FILE` inside `ioda_collector.ipynb` and run all cells.
