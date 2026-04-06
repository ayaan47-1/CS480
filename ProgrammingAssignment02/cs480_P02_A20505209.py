import sys
import os
import csv
from collections import defaultdict

def load_driving_data(path):
    with open(path, newline='') as f:
        reader = list(csv.reader(f))
    header = reader[0][1:]
    states = [h.strip() for h in header]
    dist = defaultdict(dict)
    for i in range(1, len(reader)):
        row = reader[i]
        row_state = row[0].strip()
        for j in range(1, len(row)):
            val = row[j].strip()
            if val == "" or val == "-1":
                continue
            dist[row_state][states[j-1]] = int(val)
    return states, dist

def load_parks_data(path):
    with open(path, newline='') as f:
        reader = list(csv.reader(f))
    header = reader[0][1:]
    parks_row = reader[1][1:]
    parks = {}
    for s, v in zip(header, parks_row):
        parks[s.strip()] = int(v)
    return parks

def load_zones_data(path):
    with open(path, newline='') as f:
        reader = list(csv.reader(f))
    header = reader[0][1:]
    zone_row = reader[1][1:]
    zones = {}
    zone_to_states = defaultdict(list)
    for s, z in zip(header, zone_row):
        znum = int(z)
        zones[s.strip()] = "Z" + str(znum)
        zone_to_states["Z" + str(znum)].append(s.strip())
    return zones, zone_to_states

def normalize(s):
    return s.strip().upper()

def zone_number(zlabel):
    return int(zlabel[1:])

class TripPlanner:
    def __init__(self, dist, parks, zones, zone_to_states):
        self.dist = dist
        self.parks = parks
        self.zones = zones
        self.zone_to_states = zone_to_states
        self.best = None

    def plan(self, initial, parks_min):
        start_zone = self.zones[initial]
        start_num = zone_number(start_zone)
        zones_to_visit = ["Z" + str(k) for k in range(start_num, 13)]
        self.backtrack(zones_to_visit, 0, [initial], 0, self.parks[initial], initial, parks_min)
        return self.best

    def backtrack(self, zones, idx, path, total_cost, total_parks, prev_state, parks_min):
        if idx == len(zones) - 1:
            if total_parks >= parks_min:
                self.best = (path, total_cost, total_parks)
            return
        current_zone = zones[idx]
        next_zone = zones[idx + 1]
        for s in sorted(self.zone_to_states[next_zone]):
            if s in self.dist[prev_state]:
                cost = total_cost + self.dist[prev_state][s]
                parks_sum = total_parks + self.parks[s]
                path.append(s)
                self.backtrack(zones, idx + 1, path, cost, parks_sum, s, parks_min)
                if self.best:
                    return
                path.pop()

def main():
    if len(sys.argv) != 3:
        print("ERROR: Not enough or too many input arguments.")
        return

    initial = normalize(sys.argv[1])
    parks_min = int(sys.argv[2])

    here = os.path.dirname(os.path.abspath(__file__))
    driving_csv = os.path.join(here, "driving2.csv")
    parks_csv = os.path.join(here, "parks.csv")
    zones_csv = os.path.join(here, "zones.csv")

    states, dist = load_driving_data(driving_csv)
    parks = load_parks_data(parks_csv)
    zones, zone_to_states = load_zones_data(zones_csv)

    planner = TripPlanner(dist, parks, zones, zone_to_states)
    result = planner.plan(initial, parks_min)

    print("Khan, Ayaan, A20505209 solution:")
    print("Initial state:", initial)
    print("Minimum number of parks:", parks_min)
    print()

    if result is None:
        print("Solution path: FAILURE: NO PATH FOUND")
        print("Number of states on a path: 0")
        print("Path cost: 0")
        print("Number of national parks visited: 0")
    else:
        path, cost, total_parks = result
        print("Solution path:", ", ".join(path))
        print("Number of states on a path:", len(path))
        print("Path cost:", cost)
        print("Number of national parks visited:", total_parks)

if __name__ == "__main__":
    main()