# delete head node

class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

head=Node(10)
first=Node(11)
second=Node(12)
third=Node(13)
fourth=Node(14)

#linking node
head.next=first
first.next=second
second.next=third
third.next=fourth

#deleting head
head=head.next
#printing element
temp=head
while temp:
    print(temp.data)
    temp=temp.next