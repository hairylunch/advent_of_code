from collections import Counter
import math

with open("input.txt") as f:
  lines = f.readlines()

numbers = list(map(int, lines))

counter = Counter(numbers)

print(math.prod(list(i[0] for i in counter.most_common(3))))

items_of_interest = 3
least_three = set(counter.most_common()) - set(counter.most_common(len(counter) - items_of_interest))
print(math.prod(list(i[0] for i in least_three)))
