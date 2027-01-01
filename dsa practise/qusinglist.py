class Queue:
    def __init__(self):
        self.items=[]

    def __str__(self):
        if(self.items):
            list=[str(x) for x in self.items]
            return ' '.join(list)
        else:
            return 'Queue is Empty '

    def enqueue(self,item):
        self.items.append(item)

    def dequeue(self):
        if(not self.items):
            return 'Queue is Empty'
        return self.items.pop(0)

    def peek(self):
        if(not self.items):
            return 'Queue is Empty'
        return self.items[0]

    def deleteQueue(self):
        self.items=[]
        

qq=Queue()
qq.enqueue(1)
qq.enqueue(2)
qq.enqueue(3)
qq.enqueue(4)
print(qq)
qq.dequeue()
qq.dequeue()
qq.dequeue()

print( qq.peek())