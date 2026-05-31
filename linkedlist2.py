#linked list 2
#inserting element at head or starting
# before : 10,20,30,40
# after: 5,10,20,30,40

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

#adding node at starting
new=Node(5)
new.next=head
head=new

#printing 
temp=head
while temp:
    print(temp.data)
    temp=temp.next
