# Time Complexity:
	# Worst:   O(nlogn)
	# Average: O(nlogn)
	# Best:    O(nlogn)
# Space Complexity:
	# All:     O(n)

import random
list = random.sample(range(1, 101), 100)
print('unsorted: ', list)

def merge_sort(list):
	if len(list) <= 1: # recursive excape case
		return list
	else:
		midpoint = (len(list)-1)//2 # Halfway pointer

		left_half = list[:midpoint+1]
		right_half = list[midpoint+1:]

		left_half = merge_sort(left_half)
		right_half = merge_sort(right_half)

		merged_items = merge(left_half, right_half)
		return merged_items

def merge(left, right):
	merged = []
	left_index = 0
	right_index = 0
	while left_index < len(left) and right_index < len(right):
		if left[left_index] < right[right_index]:
			merged.append(left[left_index])
			left_index += 1 # Increment 1
		else:
			merged.append(right[right_index])
			right_index += 1 # Increment 1
	while left_index < len(left):
		merged.append(left[left_index])
		left_index += 1 # Increment 1
	while right_index < len(right):
		merged.append(right[right_index])
		right_index += 1 # Increment 1
	return merged

list = merge_sort(list)
print('sorted: ',list)
