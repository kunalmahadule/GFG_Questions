# implement queqe data structure

def push(x, queue):
    queue.append(x)


def pop():
    queue.pop(0)


queue = []
n = len(queue)
# x = int(input("Enter element to push into the queue: "))
push(11, queue)
push(20, queue)
push(39, queue)
push(3, queue)

print(queue)
pop()

print(queue)