class QueueError(IndexError):
    pass


class Queue:
    def __init__(self):
        self.que =[]

    def put(self,elem):
        self.que.insert(0,elem)

    def get(self):
        if len(self.que) > 0:
            elem = self.que[-1]
            del self.que[-1]
            return elem
        else:
            raise QueueError

class SuperQueue(Queue):
    def __init__(self):
        Queue.__init__(self)

    def isempty(self):
        if len(self.que) > 0:
            return False
        else:
            return True
que = SuperQueue()
que.put(1)
que.put("dog")
que.put(False)
for i in range(4):
    if not que.isempty():
        print(que.get())
    else:
        print("Queue empty")