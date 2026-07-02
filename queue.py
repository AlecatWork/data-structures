from collections import deque


# Part 3 - Queue: Task Processor
# Using collections.deque, simulate a simple task . Write a TaskProcessor class with add_task(name) and process_next() methods. process_next() should return the oldest unprocessed task (FIFO) or None if empty.


class TaskProcessor:
    def __init__(self):
        self.tasks = deque()
    

    def add_task(self, name):
        self.tasks.append(name)
        

    def process_next(self):
        if self.tasks:
            return self.tasks.popleft()
        return None
    
    


# Test
processor = TaskProcessor()

processor.add_task("Study for test")
processor.add_task("Take a bath")
processor.add_task("Read for 10 minutes")

print(f"Processing: {processor.process_next()}")