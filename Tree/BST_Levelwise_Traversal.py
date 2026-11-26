#Structure Of Node
class Node:
	def __init__(self,val):
		self.data=val
		self.left=None
		self.right=None

class BST:
	def __init__(self):
		self.root=None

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

	#Level Wise Traversal
	def level_order(self,rt):
		if rt is None:
			print("BST Is Empty")
			return
		
		arr=[]
		lvl=0
		cnt=0
		arr.append(rt)

		while(cnt<len(arr)):
			node_count=len(arr)-cnt 
			print("\nLevel",lvl,end=":")

			for i in range(node_count):
				temp=arr[cnt]
				cnt+=1	#Number Of Nodes Visited
				print(temp.data,end=" ")	#Visiting Node
				if temp.left:
					arr.append(temp.left)
				if temp.right:
					arr.append(temp.right)
			lvl+=1


	#In-Order Traversal
	def inorder_display(self,r):
		if r==None:
			return
		self.inorder_display(r.left)
		print(r.data,end=" ")
		self.inorder_display(r.right)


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

print("\nLevel Wise Traversal:")
t.level_order(t.root)