# Time complexity:
	# Worst:   O(n)
	# Average: O(n)
	# Best:    O(1)
# Space complexity:
	# All: O(1)

import random
# Linear search can handle a shuffled list
list = random.sample(range(1, 101), 100)
search_value = int(input('input a number between 1 and 100: '))

for i in range(0,len(list)):
	if list[i] == search_value:
		print('Found at index ',i)
		print('After ', i, ' comparisons')
		break

