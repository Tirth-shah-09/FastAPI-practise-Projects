class Node:
    def __init__(self,value):
        self.value=value
        self.next=None

# class LinkedList:
#     def __init__(self,value):
#         new_Node=Node(10)
#         self.head=new_Node
#         self.tail=new_Node
#         self.length=1
    
class LinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
        self.length=0

    def append(self,value):
        new_Node=Node(value)
        if self.head is None:
            self.head=new_Node
            self.tail=new_Node
        else:
            self.tail.next=new_Node
            self.tail=new_Node
        self.length+=1

    def __str__(self):
        temp_node=self.head
        result=''
        while temp_node!= None:
            result+=str(temp_node.value)
            if temp_node.next is not None:
                result+='->'
            temp_node=temp_node.next
        return result

    def prepend(self,value):
        new_node=Node(value)
        if self.head is None:
            self.head=new_node
            self.tail=new_node
        else:
            new_node.next=self.head
            self.head=new_node
        self.length+=1
    
    def insert(self,value,index):
        new_node=Node(value)
        if(index<0 or index>self.length):
            return False
        if(self.length==0):
            self.head=new_node
            self.tail=new_node
        elif(index==0):
            new_node.next=self.head
            self.head=new_node   
        else:
            current_node=self.head
            for _ in range(index-1):
                current_node=current_node.next
            temp_node=current_node.next
            current_node.next=new_node
            new_node.next=temp_node
        self.length+=1
        return True
    
    def traversal(self):
        current=self.head
        while current:
            print(current.value)
            current=current.next

    def search(self,value)->bool:
        current=self.head
        index=-1
        while current:
            index+=1
            if current.value==value:
                return index
            current=current.next
        return -1

    def get(self,index):
        current= self.head
        if(index<0 or index>=self.length): return None
        for _ in range(index):
            if not current:
                return None

            current=current.next
        return current
    
    def set(self,index,value):
        node=self.get(index)
        if node:
            node.value=value
            return True
        return False

    def pop_first(self):
        if self.length==0:
            return None
        popped_node=self.head
        if self.length==1:
            self.head=None
            self.tail=None
        else:    
            self.head=self.head.next
        self.length-=1
        return popped_node
         

    def pop(self):
        if self.length==0:
            return None
        popped_node=self.tail
        if self.length==1:
            self.head=None
            self.tail=None
        else:
            c_node=self.head
            for _ in range(1,self.length-1):
                c_node=c_node.next
            c_node.next=None
            self.tail=c_node
        
        return popped_node

    def remove(self,index):
        if index<0 or index>=self.length:
            return None
        if index==0:
           return self.pop_first()
        prev=self.head
        for _ in range(1,index):
            prev=prev.next
        popped_node=prev.next
        next_node=popped_node.next
        prev.next= next_node
        return popped_node

node1=Node(1)
node2=Node(2)
node3=Node(3)
node4=Node(4)
node5=Node(5)
node6=Node(6)
node7=Node(7)
node8=Node(8)
node9=Node(9)

node1.next=node2
node2.next=node3
node3.next=node4
node4.next=node5
node5.next=node6
node7.next=node8
node8.next=node9
node9.next=node4

temp=node1
ll1=list()
while(temp):
    print(temp.value,end=" ")
    ll1.append(temp)
    temp=temp.next

print()
temp=node7
ll2=list()
while(temp):
    print(temp.value,end=" ")
    ll2.append(temp)
    temp=temp.next

print()
link=False
i=len(ll1)-1
j=len(ll2)-1
print(ll1[i] is not ll2[j])
while(True):
    if(i<0 or j<0):break
    if(ll1[i] is not ll2[j]):
        link=True
        print(i ,j )
        break
    i-=1
    j-=1