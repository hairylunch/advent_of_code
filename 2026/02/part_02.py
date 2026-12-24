from collections import defaultdict


with open("input.txt") as f:
  lines = f.readlines()

rail = "roygbv"

stops = lines[0].strip()
max_distance = len(rail)
# only 6 x 6 segments, pre calc them to allow for finding max distances
distances_by_begin = defaultdict(dict)
for i, begin in enumerate(rail):
  distances_to_end = defaultdict(str)
  for j, end in enumerate(rail):
    if i == j:
      distances_by_begin[begin][max_distance] = end
    elif j > i:
      distances_by_begin[begin][j-i] = end
    else:
      distances_by_begin[begin][max_distance + j-i] = end

stops_by_count = defaultdict(int)
for i in stops:
  stops_by_count[i] += 1

current_stop = "r"
possible_stops = set(stops_by_count.keys())
visited_stops = set()
total_distance = 0
while possible_stops:
  for i in range(max_distance, 0, -1):
    next_potential_stop = distances_by_begin[current_stop][i]
    if next_potential_stop in stops_by_count and next_potential_stop not in visited_stops:
      total_distance += i
      total_distance += max_distance * (stops_by_count[next_potential_stop]-1)
      current_stop = next_potential_stop
      possible_stops.remove(next_potential_stop)
      visited_stops.add(next_potential_stop)
      break
print(total_distance)
