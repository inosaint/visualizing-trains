#!/usr/bin/env python3
import csv
import json
from collections import defaultdict

# Read CSV and build station connections
stations = defaultdict(set)
all_stations = set()

with open('trains-full.csv', 'r', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        from_station = row['from_station_name'].strip()
        to_station = row['to_station_name'].strip()

        # Skip invalid entries
        if not from_station or not to_station or from_station == to_station:
            continue

        # Track all stations
        all_stations.add(from_station)
        all_stations.add(to_station)

        # Add bidirectional connection
        stations[from_station].add(to_station)

# Ensure all referenced stations exist (even with empty imports)
for station in all_stations:
    if station not in stations:
        stations[station] = set()

# Convert to required JSON format
output = []
for station_name in sorted(stations.keys()):
    connections = sorted(list(stations[station_name]))
    output.append({
        "name": station_name,
        "imports": connections
    })

# Write to JSON file
with open('trains-full.json', 'w', encoding='utf-8') as jsonfile:
    json.dump(output, jsonfile, indent=2, ensure_ascii=False)

print(f"✓ Converted {len(output)} stations to trains-full.json")
print(f"✓ Total connections: {sum(len(s['imports']) for s in output)}")
