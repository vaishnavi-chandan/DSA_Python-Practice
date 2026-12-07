class Node:
    def __init__(self, value):
        self.left=None
        self.data=value
        self.right=None

class BST:
    def __init__(self):
        self.root=None
    def insert(self, new_node):
        if self.root is None:
            self.root=new_node
            return
        else:
            temp=self.root
            while True:
                if new_node.data<temp.data:
                    if temp.left is None:
                        temp.left=new_node
                        return
                    else:
                        temp=temp.left
                else:
                    if temp.right is None:
                        temp.right=new_node
                        return
                    else:
                        temp=temp.right
def inorder(temp):  #recursive method
    if temp is None:
        return
    else:
        # self.inorder(rt.left)
        # print(rt.data, end=" ")
        # if rt.left is None and rt.left is None:
        #     self.lcnt += 1
        # self.inorder(rt.right)

        inorder(temp.left)
        print(temp.data, end=" ")
        inorder(temp.right)

# def preorder(self, rt):
#     if rt is None:
#         return
#     else:

def find_minmax(self,rt):
    temp=rt
    while temp.left is not None:
        temp=temp.left
    print("min value:", temp.data)
    temp=rt
    while temp.right:
        temp=temp.right
    print("max value:", temp.data)

btree=BST()
btree.insert(Node(10))
btree.insert(Node(36))
btree.insert(Node(63))
btree.insert(Node(5))
btree.insert(Node(3))
btree.insert(Node(9))
btree.insert(Node(2))
btree.insert(Node(8))
inorder(btree.root)