# from collections import deque

# q=deque()
# q.append(1)
# q.append(2)
# q.append(3)
# q.append(4)
# q.popleft()

# print(type(q))
from queue import Queue

q=Queue()
q.put(1)
q.put(2)
q.put(3)
q.put(4)
for ele in q:
    print(ele)
print(q.get())
print(q.get())
