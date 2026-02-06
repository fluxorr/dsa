class doublyNode:
    def __init__(self, value, next=None, prev=None):
        self.value = value
        self.next = next
        self.prev = prev

    def __str__(self):
        return str(self.value)
    

head = tail = doublyNode(1)

# Display O(n)

def display(head):
    curr = head
    elements = []
    while curr:
        elements.append(str(curr.value))
        curr = curr.next
    print('<->'.join(elements))


# Insert at beginning O(1)

def insertAtBeginning(head, tail,value ):
    newNode = doublyNode(value, next=head)
    head.prev = newNode
    return newNode, tail


head , tail = insertAtBeginning(head, tail, 9)



# Insert at end  O(1)

def insertAtEnd(head, tail, value):
    newNode = doublyNode(value, prev=tail)
    tail.next = newNode
    return head,newNode

head,tail = insertAtEnd(head,tail, 12)

display(head)



# prev <-> Node <-> next