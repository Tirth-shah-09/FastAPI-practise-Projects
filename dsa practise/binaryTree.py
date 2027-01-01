from qusinglinked_list import Queue

class TreeNode:
    def __init__(self,data):
        self.data=data
        self.leftChild=None
        self.rightChild=None
    
    # def __str__(self, level=0):
    #     ret=' '*level + str(self.data)+'\n'
    #     for child in self.children:
    #         ret=ret+ child.__str__(level+1)
    #     return ret

    def addLChild(self,TreeNode):
        self.leftChild=TreeNode

    def addRChild(self,TreeNode):
        self.rightChild=TreeNode

    def levelOrderTraversal(self,rootNode):
        if not rootNode:
            return
        else:
            customQueue=Queue()
            customQueue.enqueue(rootNode)
            while not (customQueue.isEmpty()):
                root=customQueue.dequeue()
                print(root.value.data)
                if(root.value.leftChild is not None):
                    customQueue.enqueue(root.value.leftChild)  
                if(root.value.rightChild is not None):
                    customQueue.enqueue(root.value.rightChild)

    def search(self,rootNode,target):
        if(not rootNode):
            return 'Tree is Empty'
        else:
            customQueue=Queue()
            customQueue.enqueue(rootNode)
            while(not customQueue.isEmpty()):
                root=customQueue.dequeue()
                if(root.value.data==target): return 'Success'
                if(root.value.leftChild):
                    customQueue.enqueue(root.value.leftChild)
                if(root.value.rightChild):
                    customQueue.enqueue(root.value.rightChild)
        return 'Value not found'

    def insertNode(self,rootNode,value):
        node=TreeNode(value)
        if(not rootNode):
            rootNode=node
            return 'Tree is Empty'
        else:
            customQueue=Queue()
            customQueue.enqueue(rootNode)
            while(not customQueue.isEmpty()):
                root=customQueue.dequeue()
                if(root.value.leftChild):
                   customQueue.enqueue(root.value.leftChild)
                else:
                    root.value.leftChild=node
                    return 'Insertion Successful'

                if(root.value.rightChild):
                    customQueue.enqueue(root.value.rightChild)
                else:
                    root.value.rightChild=node
                    return 'Insertion Successful'
    def getDeepestNode(self,rootNode):
        deepestNode=None
        if(not rootNode):
            return 'Tree is Empty'
        else:
            customQueue=Queue()
            customQueue.enqueue(rootNode)
            while(not customQueue.isEmpty()):
                root=customQueue.dequeue()
                if(root.value.leftChild):
                    customQueue.enqueue(root.value.leftChild)
                else:
                    deepestNode=root.value.data
                
                if(root.value.rightChild):
                    customQueue.enqueue(root.value.rightChild)
                else:
                    deepestNode=root.value.data
        return deepestNode
                
    def replacetargetAnddeepest(self,rootNode,target,deepest):
        lastNode=None
        ok=False
        if(not rootNode):
            return 'The tree is Empty'
        else:
            customQueue=Queue()
            customQueue.enqueue(rootNode)
            while(not customQueue.isEmpty()):
                root=customQueue.dequeue()
                if(root.value.data==target):
                    root.value.data=deepest
                    ok=True
                if(root.value.leftChild):
                    customQueue.enqueue(root.value.leftChild)
                else:
                    lastNode=root

                if(root.value.rightChild):
                    customQueue.enqueue(root.value.rightChild)
                else:
                    lastNode=root
            if(ok): lastNode.value.data=target
            else: return 'Node not Found'

    def deletetarget(self,rootNode,target):
        if(not rootNode): return 'Tree is Empty'
        else:
            deepest=rootNode.getDeepestNode(rootNode)
            lastNode=None
            rootNode.replacetargetAnddeepest(rootNode,'hotDrink',deepest)
            customQueue=Queue()
            customQueue.enqueue(rootNode)
            while(not customQueue.isEmpty()):
                root=customQueue.dequeue()

                if(root.value.leftChild):
                    if(root.value.leftChild.data==target):
                        root.value.leftChild=None
                    else:
                        customQueue.enqueue(root.value.leftChild)
                    
                if(root.value.rightChild):
                    if(root.value.rightChild.data==target):
                        root.value.rightChild=None
                    else:
                        customQueue.enqueue(root.value.rightChild)
                                        
        
    
node1=TreeNode('coldDrink')
node2=TreeNode('hotDrink')
tree=TreeNode('Drinks')
tree.addLChild(node1)
tree.addRChild(node2)
node3=TreeNode('cola')
node4=TreeNode('fanta')
node1.addLChild(node3)
node1.addRChild(node4)
node5=TreeNode('Tea')
node6=TreeNode('Coffee')
node2.addLChild(node5)
node2.addRChild(node6)


tree.insertNode(tree,'CocaCola')
tree.insertNode(tree,'CocaCola22')
tree.levelOrderTraversal(tree)
tree.deletetarget(tree,'hotDrink')
print("Updated Tree")
# deepest=tree.getDeepestNode(tree)
tree.levelOrderTraversal(tree)
# print(tree.replacetargetAnddeepest(tree,'hotDrink',deepest))
