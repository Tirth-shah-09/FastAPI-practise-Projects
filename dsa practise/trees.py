class TreeNode:
    def __init__(self,data,children=[]):
        self.data=data
        self.children=children
    
    def __str__(self, level=0):
        ret=' '*level + str(self.data)+'\n'
        for child in self.children:
            ret=ret+ child.__str__(level+1)
        return ret

    def addChild(self,TreeNode):
        self.children.append(TreeNode)
        
node1=TreeNode('coldDrink',[])
node2=TreeNode('hotDrink',[])
tree=TreeNode('Drinks',[])
tree.addChild(node1)
tree.addChild(node2)
node3=TreeNode('cola',[])
node4=TreeNode('fanta',[])
node1.addChild(node3)
node1.addChild(node4)
node5=TreeNode('Tea',[])
node6=TreeNode('Coffee',[])
node2.addChild(node5)
node2.addChild(node6)
print(tree)