class singlyNode:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

    def __str__(self):
        return str(self.value)


Head = singlyNode(1)
A = singlyNode(2)
B = singlyNode(3)
C = singlyNode(4)


Head.next = A
A.next = B
B.next = C

# Traverse the list O(n)

curr = Head

while curr: #check until curr is none
    # print(curr)
    curr = curr.next


# Display LL function O(n)

def display(head):
    curr = head
    elements = []
    while curr:
        elements.append(str(curr.value))
        curr = curr.next
    
    print(' -> '.join(elements))

display(Head)


# Search for node value O(n)

def search(head, val):
    curr = head
    while curr:
        if val == curr.value:
            return True
        curr = curr.next
    
    return False

print(search(Head, 3))
print(search(Head, 5))


