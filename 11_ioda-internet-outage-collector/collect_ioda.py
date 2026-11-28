"""Collect regional internet connectivity signals (BGP, active probing, latency)
from Georgia Tech's IODA v2 API across all 31 provinces of Iran.
"""

import os
import time
from datetime import datetime, timezone
import pandas as pd
import requests

START_DATE = datetime(2018, 1, 1)
END_DATE = datetime(2018, 1, 11)
OUTPUT_FILE = "ioda_iran_signals.csv"

BASE_URLS = [
    "https://api.ioda.inetintel.cc.gatech.edu/v2",
    "https://ioda.inetintel.cc.gatech.edu/api/v2",
]
DATASOURCES = ["bgp", "ping-slash24", "ping-slash24-latency"]
TIMEOUT = 45
RETRIES = 3

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; IODA-Research-Collector/1.0)",
    "Accept": "application/json",
}

# Complete IODA region codes for Iran's 31 provinces
REGIONS = [
    {"code": "1804", "name": "Alborz"},
    {"code": "1805", "name": "Ardabil"},
    {"code": "1806", "name": "Bushehr"},
    {"code": "1807", "name": "Chahar Mahall and Bakhtiari"},
    {"code": "1808", "name": "East Azerbaijan"},
    {"code": "1809", "name": "Esfahan"},
    {"code": "1810", "name": "Fars"},
    {"code": "1811", "name": "Gilan"},
    {"code": "1812", "name": "Golestan"},
    {"code": "1813", "name": "Hamadan"},
    {"code": "1814", "name": "Hormozgan"},
    {"code": "1815", "name": "Ilam"},
    {"code": "1816", "name": "Kerman"},
    {"code": "1817", "name": "Kermanshah"},
    {"code": "1818", "name": "Khuzestan"},
    {"code": "1819", "name": "Kohgiluyeh and Boyer-Ahmad"},
    {"code": "1820", "name": "Kordestan"},
    {"code": "1822", "name": "Lorestan"},
    {"code": "1823", "name": "Markazi"},
    {"code": "1824", "name": "Mazandaran"},
    {"code": "1825", "name": "North Khorasan"},
    {"code": "1826", "name": "Qazvin"},
    {"code": "1827", "name": "Qom"},
    {"code": "1828", "name": "Razavi Khorasan"},
    {"code": "1829", "name": "Semnan"},
    {"code": "1830", "name": "Sistan and Baluchestan"},
    {"code": "1831", "name": "South Khorasan"},
    {"code": "1832", "name": "Tehran"},
    {"code": "1833", "name": "West Azerbaijan"},
    {"code": "1834", "name": "Yazd"},
    {"code": "1835", "name": "Zanjan"},
]


def to_unix_utc(dt: datetime) -> int:
    return int(dt.replace(tzinfo=timezone.utc).timestamp())


def pick_active_endpoint(session: requests.Session) -> str:
    # Probe candidate API domains and return the first reachable one
    for base_url in BASE_URLS:
        try:
            probe = f"{base_url}/signals/raw/region/1832?from=1514764800&until=1514851200&datasource=bgp"
            if session.get(probe, headers=HEADERS, timeout=8).status_code == 200:
                return base_url
        except requests.RequestException:
            continue
    return BASE_URLS[0]


def fetch_region_signals(session, base_url, region_code, region_name, start_ts, end_ts):
    rows = []
    for ds in DATASOURCES:
        url = f"{base_url}/signals/raw/region/{region_code}"
        params = {"from": start_ts, "until": end_ts, "datasource": ds}
        payload = None

        for attempt in range(1, RETRIES + 1):
            try:
                resp = session.get(url, params=params, headers=HEADERS, timeout=TIMEOUT)
                if resp.status_code == 200:
                    payload = resp.json()
                    break
                if resp.status_code == 429:
                    time.sleep(2 * attempt)
                else:
                    break
            except requests.RequestException:
                time.sleep(1)

        if not payload:
            continue

        for group in payload.get("data", []):
            if not isinstance(group, list):
                continue
            for signal in group:
                if not isinstance(signal, dict) or signal.get("datasource") != ds:
                    continue
                values = signal.get("values", [])
                sig_from, step = signal.get("from"), signal.get("step")
                if sig_from is None or step is None:
                    continue
                for i, val in enumerate(values):
                    if val is None:
                        continue
                    ts = sig_from + i * step
                    rows.append({
                        "timestamp": ts,
                        "date_utc": datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
                        "province_code": region_code,
                        "province": region_name,
                        "datasource": ds,
                        "value": val,
                    })
    return rows


def run_collection(start_date=START_DATE, end_date=END_DATE, output_file=OUTPUT_FILE):
    if os.path.exists(output_file):
        os.remove(output_file)

    session = requests.Session()
    base_url = pick_active_endpoint(session)
    start_ts, end_ts = to_unix_utc(start_date), to_unix_utc(end_date)

    print(f"Connected endpoint : {base_url}")
    print(f"Window (UTC)       : {start_date:%Y-%m-%d} -> {end_date:%Y-%m-%d}")
    print(f"Target provinces   : {len(REGIONS)}\n")

    total_rows = 0
    for idx, region in enumerate(REGIONS, 1):
        print(f"[{idx:02d}/{len(REGIONS)}] Fetching {region['name']}...", end=" ")
        rows = fetch_region_signals(session, base_url, region["code"], region["name"], start_ts, end_ts)
        if rows:
            df_batch = pd.DataFrame(rows)
            exists = os.path.isfile(output_file)
            df_batch.to_csv(output_file, mode="a", header=not exists, index=False, encoding="utf-8-sig")
            total_rows += len(rows)
            print(f"+{len(rows):,} rows (total: {total_rows:,})")
        else:
            print("no data returned")
        time.sleep(0.5)

    print(f"\nFinished. Saved {total_rows:,} rows to {output_file}.")


if __name__ == "__main__":
    run_collection()
