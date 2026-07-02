

class Node:
    """A single node in a linked list."""

    def __init__(self, value):
        self.value = value   # The data this node holds
        self.next = None     # Reference to the next node (None if this is the last)

    def __repr__(self):
        return f"Node({self.value})"
    


class LinkedList:
    """A singly linked list."""

    def __init__(self):
        self.head = None  # The list starts empty

    def insert_at_beginning(self, value):
        """Add a new node at the front of the list. O(1) time."""
        new_node = Node(value)
        new_node.next = self.head  # New node points to the old head
        self.head = new_node       # New node becomes the new head

    def insert_at_end(self, value):
        """Add a new node at the end of the list. O(n) time — must traverse to the end."""
        new_node = Node(value)
        if self.head is None:      # List is empty
            self.head = new_node
            return
        current = self.head
        while current.next:        # Walk to the last node
            current = current.next
        current.next = new_node    # Last node now points to the new node

    def search(self, target):
        """Find a value in the list. Returns True/False. O(n) time."""
        current = self.head
        while current:
            if current.value == target:
                return True
            current = current.next  # Follow the pointer to the next node
        return False

    def display(self):
        """Print the list in a readable format."""
        elements = []
        current = self.head
        while current:
            elements.append(str(current.value))
            current = current.next
        print(" -> ".join(elements) + " -> None")


    

    def delete(self, target):
        """Remove the first node with the given value. Return True if found, False if not."""
        current = self.head
        prev = None


        if current is None:               
            return False 
        
        if current.value == target:     #deleting head
            self.head = current.next
            return True
        
        prev = current 
        current = current.next
        while current:  #delete middle/tail
            if current.value == target:
                prev.next = current.next
                return True
            
            prev = current
            current = current.next
        
        return False         #target not found
            

    
                
           
        


    def length(self):
        """Return the number of nodes in the list. O(n) time."""
        # count every node
        count = 0     
        current = self.head

        while current:
            count += 1
            current = current.next    #next node

        return count 
        



    def to_list(self):
        """Convert the linked list to a Python list. Returns a list of values."""
        data = []       #creates an empty list

        current = self.head

        while current: 
            data.append(current.value)      #adds each value to the list
            current = current.next

        return data      #returns list 



        





# Create a linked list and add some values
my_list = LinkedList()
my_list.insert_at_beginning(3)
my_list.insert_at_beginning(2)
my_list.insert_at_beginning(1)
my_list.insert_at_end(4)

my_list.display()
# Output: 1 -> 2 -> 3 -> 4 -> None

print(my_list.search(3))   # True
print(my_list.search(99))  # False



# Test methods 
ll = LinkedList()
for val in [10, 20, 30, 40, 50]:
    ll.insert_at_end(val)

ll.display()           # 10 -> 20 -> 30 -> 40 -> 50 -> None
print(ll.length())     # 5
ll.delete(30)
ll.display()           # 10 -> 20 -> 40 -> 50 -> None
print(ll.to_list())    # [10, 20, 40, 50]