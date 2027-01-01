class Node:
    def __init__(self,value):
        self.value=value
        self.next=None

    def __str__(self):
        return str(self.value)

class LinkedList:
    def __init__(self):
        self.head=None
        self.tail=None

    def __iter__(self):
        currNode=self.head
        while currNode:
            yield currNode
            currNode=currNode.next


    def add(self,value):
        nod=Node(value)
        if(not self.head):
            self.head=nod
            self.tail=nod

        else:
            self.tail.next=nod
            self.tail=nod

    def __str__(self):
        s=[]
        if(self.head):
            curr=self.head
            while(curr):
                s.append(str(curr.value))
                curr=curr.next
            return ' '.join(s)

ll=LinkedList()
ll.add(1)
ll.add(2)
ll.add(3)
class Queue:
    def __init__(self):
        self.linkedlist=LinkedList()

    def __str__(self):
        values=[str(x) for x in self.linkedlist]
        return ' '.join(values)

    def enqueue(self,value):
        node=Node(value)
        if(self.linkedlist.head==None):
            self.linkedlist.head=node
            self.linkedlist.tail=node
        else:
            self.linkedlist.tail.next=node
            self.linkedlist.tail=node

    def isEmpty(self):
        if(self.linkedlist.head==None):return True
        else: return False

    def dequeue(self):
        if(self.isEmpty()): return 'Queue is already empty' 
        else:
            tempNode=self.linkedlist.head
            if(self.linkedlist.head==self.linkedlist.tail):
                self.linkedlist.head=None
                self.linkedlist.tail=None
            else:
                self.linkedlist.head=self.linkedlist.head.next

        return tempNode

    def peek(self):
        if(self.isEmpty()): return 'Queue is Empty'
        else:
            return self.linkedlist.head
q=Queue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
q.enqueue(4)
print(q.dequeue())
print(q.dequeue())
print(q.peek())
print(q)