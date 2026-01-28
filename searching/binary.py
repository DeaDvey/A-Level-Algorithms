# Time complexity:
	# Worst:   O(logn)
	# Average: O(logn)
	# Best:    O(1)
# Space complexity:
	# All:     O(1)

# Binary searches require a sorted list
list = range(1,101)
search_value = int(input('input a number between 1 and 100: '))

left = 0
right = len(list)-1
comparisons = 0

while left <= right:
	middle = (left+right)//2
	comparisons += 1
	if list[middle] == search_value:
		print('Found at index ',middle)
		print('After ', comparisons, ' comparisons')
		break
	else:
		if list[middle] < search_value:
			left = middle + 1 # Set left to just after middle
		elif list[middle] > search_value:
			right = middle - 1 # Set right to just before middle

