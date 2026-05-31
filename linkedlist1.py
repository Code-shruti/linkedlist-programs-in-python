#linked list 
#one node hold two parts 
#1.data
#2.address of next node

class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

#creating node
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

#printing node
temp =head
while temp:
    print(temp.data)
    temp=temp.next