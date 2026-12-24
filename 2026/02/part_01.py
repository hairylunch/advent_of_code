with open("input.txt") as f:
  lines = f.readlines()

rail = "roygbv"

stops = lines[0].strip()
# only 6 x 6 segments, pre calc them
distances = {}
for i, begin in enumerate(rail):
  for j, end in enumerate(rail):
    if i == j:
      distances[(begin, end)] = len(rail)
    elif j > i:
      distances[(begin, end)] = j - i
    else:
      distances[(begin, end)] = len(rail) + j - i

# first part of stops is from r to initial stop
total_distance = distances[("r", stops[0])]
for i, begin in enumerate(stops[:-1]):
  end = stops[i+1]
  total_distance += distances[(begin, end)]

print(total_distance)

