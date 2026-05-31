#add element at last of list

class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

#create node
head=Node(10)
second=Node(20)
third=Node(30)
fourth=Node(40)
fifth=Node(50)

#linking node
head.next=second
second.next=third
third.next=fourth
fourth.next=fifth

#inserting node at last

new=Node(60)
fifth.next=new

#printing node

temp=head
while temp:
    print(temp.data)
    temp=temp.next

