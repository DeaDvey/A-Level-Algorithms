# Time complexity
	# Worst:   O(n²)
	# Average: O(nlogn)
	# Best:    O(nlogn)
# Space complexity
	# Worst:   O(n)
	# Average: O(logn)
	# Best:    O(logn)

import random
list = random.sample(range(1, 101), 100)
print('unsorted: ', list)

def quick_sort(list,start,end):
	if start < end:
		split = partition(list,start,end)
		quick_sort(list,start,split-1)
		quick_sort(list,split+1,end)
	return list
def partition(list,start,end):
	pivot = list[start]
	left = start+1
	right = end
	done = False # while loop exit flag
	while done == False:
		while left <= right and list[left] <= pivot:
			left = left + 1
		while right >= left and list[right] >= pivot:
			right = right - 1
		if right < left: # Pivots have crossed over
			done = True # Exit flag
		else: # Swap left & right
			temp = list[left]
			list[left] = list[right]
			list[right] = temp
	# Swap pivot & right mark
	temp = list[start]
	list[start] = list[right]
	list[right] = temp
	return right

list = quick_sort(list,0,len(list)-1)
print('sorted: ', list)
