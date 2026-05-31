#deleting middle node

class Node:
    def __init__(self,data):
        self.next=None
        self.data=data

#creating node
head=Node(10)
first=Node(20)
second=Node(30)
third=Node(40)

#linking node
head.next=first
first.next=second
second.next=third

#delete node second 
first.next=third

temp=head
while temp:
    print(temp.data)
    temp=temp.next