#insert element at any position
#before:10,20,30,40
#after:10,20,30,50,40

class Node:
    def __init__(self,data):
        self.next=None
        self.data=data

#creating node
head=Node(10)
second=Node(20)
third=Node(30)
fourth=Node(40)
fifth=Node(60)

#linking node
head.next=second
second.next=third
third.next=fourth
fourth.next=fifth

#adding element after new after fourh 50
new = Node(50)

new.next=fourth.next
fourth.next=new

#printing list
temp=head
while temp:
    print(temp.data)
    temp=temp.next
    