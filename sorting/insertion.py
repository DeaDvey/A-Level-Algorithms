# Time Complexity
	# Worst:   O(n²)
	# Average: O(n²)
	# Best:    O(n)
# Space Complexity
	# All:     O(1)

import random
list = random.sample(range(1, 5), 4)
print('unsorted: ', list)

for i in range(1,len(list)-1):
	j = i
	while j > 0 and (list[j-1] > list[j]):
		# Swap items
		temp = list[j]
		list[j] = list[j-1]
		list[j-1] = temp
		j = j-1
	print(list)

print('sorted: ', list)
