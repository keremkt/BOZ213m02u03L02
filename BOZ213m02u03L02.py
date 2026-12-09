# BOZ213m02u03L02: 3.2.9 LAB Queue (Kuyruk - Sıra) diğer adıyla FIFO
class QueueError(IndexError):  # Yeni exception için base class seçin.
    pass


class Queue:
    def __init__(self):
        self.__queue = []

    def put(self, elem):
        self.__queue.insert(0, elem)

    def get(self):
        if len(self.__queue) == 0:
            raise QueueError
        val = self.__queue[-1]
        del self.__queue[-1]
        return val


que = Queue()
que.put(1)
que.put("kuş")
que.put(False)
try:
    for i in range(4):
        print(que.get())
except:
    print("Queue error")
