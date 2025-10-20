from Stack import Stack


class Queue:
    def __init__(self, size):
        self.size = size
        self.array = [None] * size
        self.front = 0
        self.rear = 0

    def is_full(self):
        return (self.rear + 1) % self.size == self.front

    def is_empty(self):
        return self.front == self.rear

    def enqueue(self, new_element):
        if not self.is_full():
            self.array[self.rear] = new_element
            self.rear = (self.rear + 1) % self.size
        else:
            print("Queue is full, cannot add element!")

    def dequeue(self):
        if not self.is_empty():
            result = self.array[self.front]
            self.front = (self.front + 1) % self.size
            return result
        else:
            print("Queue is empty, cannot remove element!")
            return None




q = Queue(8)
st = Stack()

q.enqueue('N')
q.enqueue('A')
q.enqueue('H')
q.enqueue('R')
q.enqueue('İ')
q.enqueue('M')
q.enqueue('E')

for i in range(7):
    ele = q.dequeue()
    st.push(ele)

for i in range(7):
    print(st.pop(), end="")
print()
