# delete last node of list

class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

#creating node
head=Node(10)
second=Node(20)
third=Node(30)
fourth=Node(40)

#linking node 
head.next=second
second.next= third
third.next=fourth

#deleting last node 
third.next=None

#printing node

temp=head
while temp:
    print(temp.data)
    temp=temp.next