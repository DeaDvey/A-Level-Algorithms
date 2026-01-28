# Time Complexity:
	# Worst:   O(n²)
	# Average: O(n²)
	# Best:    O(n)
# Space Complexity:
	# All:     O(1)

import random
list = random.sample(range(1, 101), 100)
print('unsorted: ', list)

for i in range(1,len(list)):
	for j in range(0,len(list)-i):
		# If current element is larger than the next element
		if list[j] > list[j+1]: # Swap items
			temp = list[j]
			list[j] = list[j+1]
			list[j+1] = temp
		# If current element is smaller than the next element
		else: # Do not swap items
			continue

print('sorted: ', list)
