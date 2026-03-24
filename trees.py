tree = [
	[1,10,3],
	[2,5,5],
	[-1,3,-1],
	[6,23,4],
	[-1,34,-1],
	[-1,8,-1],
	[-1,17,-1]
]

def inorder(i):
	# LEFT
	if tree[i][0] != -1:
		inorder(tree[i][0])
	# ROOT
	print(tree[i][1])
	# RIGHT
	if tree[i][2] != -1:
		inorder(tree[i][2])

def preorder(i):
	# ROOT
	print(tree[i][1])
	# LEFT
	if tree[i][0] != -1:
		preorder(tree[i][0])
	# RIGHT
	if tree[i][2] != -1:
		preorder(tree[i][2])

def postorder(i):
	# LEFT
	if tree[i][0] != -1:
		postorder(tree[i][0])
	# RIGHT
	if tree[i][2] != -1:
		postorder(tree[i][2])
	# ROOT
	print(tree[i][1])

print("Pre Order")
preorder(0)
print("In Order")
inorder(0)
print("Post Order")
postorder(0)

