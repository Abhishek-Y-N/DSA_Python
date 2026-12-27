#Structure Of Node
class Node:
	def __init__(self,val):
		self.data=val
		self.left=None
		self.right=None

class BST:
	
	def __init__(self):
		self.root=None
		self.count=0

	 #Function to insert node
	def insert(self,newnode):
		if self.root==None:
			self.root=newnode
			return

		temp=self.root
		while True:
			if newnode.data<temp.data:
				if temp.left==None:
					temp.left=newnode
					return
				else:
					temp=temp.left 
			else:
				if temp.right==None:
					temp.right=newnode
					return
				else:
					temp=temp.right

	#function to delete node
	def delete(self,rt,val):
		if rt is None:
			return rt
		if val<rt.data:
			rt.left=self.delete(rt.left,val)
		elif val>rt.data:
			rt.right=self.delete(rt.right,val)
		else:
			#Node with right child only
			if rt.left is None:
				return rt.right
			#Node eith left child only
			if rt.right is None:
				rt.left

			#Node has both childerens
			succ=self.ger_successer(rt)
			rt.data=succ.data
			rt.right=self.delete(rt.right,succ.data)
			
		
	#In-Order Traversal
	def inorder_display(self,r):
		if r==None:
			return
		self.inorder_display(r.left)
		print(r.data,end=" ")
		self.inorder_display(r.right)

	#Counting all leaf nodes
	def count_leafNode(self,r):
		if r is None:
			return
		else:
			self.count_leafNode(r.left)
			if r.left is None and r.right is None:
				self.count+=1
			self.count_leafNode(r.right)

	#count all non-leaf nodes
	def count_nonLeaf(self, r):
		if r is None:
			return
		else:
			self.count_nonLeaf(r.left)
			if r.left is not None or r.right is not None:
				self.count += 1
			self.count_nonLeaf(r.right)

	#Counting all nodes
	def countAll(self,r):
		if r is None:
			return
		else:
			self.countAll(r.left)
			if r.left is not None or r.right is not None:
				self.count+=1
			self.countAll(r.right)

	#Function to serch Node in tree
	def search(self,key):
		temp=self.root
		while temp:
			if temp.data==key:
				return True
			elif key<temp.data:
				temp=temp.left
			else:
				temp=temp.right
		return False
			
t=BST()
t.insert(Node(27))
t.insert(Node(14))
t.insert(Node(19))
t.insert(Node(35))
t.insert(Node(31))
t.insert(Node(10))
t.insert(Node(42))
t.insert(Node(15))
t.insert(Node(55))
t.insert(Node(92))
t.insert(Node(50))
t.insert(Node(-3))

print("\nIn-Order:",end="")
t.inorder_display(t.root)

if t.search(10):
	print("\nNode Is Present")
else:
	print("\nNode Is Not Present")

t.count_leafNode(t.root)
print("\nTotal Number Of Leaf Nodes:",t.count)

t.countAll(t.root)
print("\nTotal Number Of Nodes:",t.count)

t.count_nonLeaf(t.root)
print("\nTotal Number Of Non Leaf Nodes:",t.count)

