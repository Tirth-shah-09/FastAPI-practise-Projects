# class CircularQueue:
#     def __init__(self,maxSize):
#         self.top=-1
#         self.start=-1
#         self.items=[None]*maxSize
#         self.maxSize=maxSize

#     def __str__(self):
#         ll=[str(x) for x in self.items]
#         return ' '.join(ll)
    
#     def isFull(self):
#         if(self.start==self.top+1): return True
#         elif(self.start==0 and self.top+1==self.maxSize):
#             return True
#         else:
#             return False

#     def isEmpty(self):
#         if(self.top==-1):return True
#         else: return False

#     def enqueue(self,value):
#         if(self.isFull()):
#             return 'Element cannot be inserted because Queue is Full'
#         else:
#             if(self.top+1==self.maxSize):
#                 self.top=0
#             else:
#                 self.top+=1
#                 if(self.start==-1):
#                     self.start+=1
#             self.items[self.top]=value
#             return 'element inserted at the required position'

#     def dequeue(self):
#         if(self.isEmpty()):
#             return 'No element is present in Queue , its Empty'
#         else:
#             firstElement=self.items[self.start]
#             start=self.start
#             if(self.start==self.top):
#                 self.start=-1
#                 self.top=-1
#             elif self.start+1==self.maxSize:
#                 self.start=0
#             else:
#                 self.start+=1
#             self.items[start]=None
#             return firstElement
            

# qq=CircularQueue(3)
# qq.enqueue(1)
# qq.enqueue(2)
# qq.enqueue(3)
# qq.dequeue()
# qq.dequeue()
# print()
class Node:
    def __init__(self,value):
        self.value=value
        self.next=None

    def __str__(self):
        return str(self.value)


n1=Node(1)
n2=Node(2)
val=n1.__str__()
print(val)