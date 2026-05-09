# #print number 1 to 5

# i=1
# while(i<=5):
#     print("number: ",i)
#     i+=1
# print("loop ended")

# #print 5 to 1
# i=5
# while(i>=1):
#     print("number: ",i)
#     i-=1

# #print number 1 to 100
# i=1
# while(i<=100):
#     print("number: ",i)
#     i+=1
# print("Number 1 to 100")
# print("----------------------------------")

# #print number 100 to 1
# i=100
# while(i>=1):
#     print("Number: ",i)
#     i-=1
# print("number 100 to 1")
# print("------------------------------------")

# i=int(input("Enter number: "))
# print("table of: ",i)
# j=1
# while(j<=10):
#     print(i*j)
#     j+=1
# print("-----------------------------")

# #print the element fom the following list using loop
# i= [1,4,8,9,14,33,22,100,41,88,91]
# # print(i[0])  print by index
# # print(i[1])
# # print(i[2])

# idx=0
# while(idx<len(i)):
#     print(i[idx])
#     idx+=1

#search for specific number in x in this tuple using loop
i= [1,4,8,9,14,33,22,100,41,88,91]
search_num = int(input("Enter number for search :"))
j=0
while(j<len(i)):
    if(i[j]==search_num):
        print("number found",j)
    j+=1


