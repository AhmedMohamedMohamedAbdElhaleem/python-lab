import random

# choice= input("enter Temperature unit to convert to (C/F): ")


# answer 1

# print("Temperature Converter")
# print(""" 

# 1. Celsius to Fahrenheit
# 2. Fahrenheit to Celsius
# 3. Celsius to Kelvin
# 4. Kelvin to Celsius
#       """)


# choose= int(input("Choose conversion (1-4):"))

# choose_temp= float(input("Enter temperature: "))


# def c_to_f(c):
#     f= (c * 9/5) + 32
#     return f


# def f_to_c(f):
#     c= (f - 32) * 5/9
#     return c

# def c_to_k (c):

#     k=c + 273.15
#     return k

# def k_to_c (k):
#     c=k-273.15
#     return c





# if choose==1 :
#     print(c_to_f(choose_temp))

# elif choose==2:

#    print( f_to_c(choose_temp))

# elif choose==3:
#    print( c_to_k(choose_temp))

# elif choose==4:
#    print( k_to_c(choose_temp))

# else :
#     print("invalid value ")






# answer2



# l=[]    
# sum=0
# avg=1

# num_of_items= int(input("enter number of elments"))

# for i in range(num_of_items):

#     num= int(input(f"Enter number {i}: "))

   

#     l.append(num)



# print(f"Original list:{l}")

# for i in l :

    

#     sum+=i




# print(f"sum is : {sum}")
# print(f"avg is : {sum/len(l)}")

# print(f"max is :{max(l)}")

# print(f"min is :{min(l)}")


# r=[]

# for i in l:
#     if i not in r :
#         r.append(i)
            



# print(r)


# print(r.sort)
# print(r.reverse)

# even=[]
# odd=[]

# for i in r :
#     if i % 2 == 0:
#         even.append(i)
#     elif i% 2 ==1 : 
#         odd.append(i)
# print(f"odd is : {odd}")
# print(f"even is : {even}")




# answer 3

# space=0
# count=0
# count_w=0
# freq={}
# comm=0
# commList=[]





# text=input("enter a text ").lower()
# for i in text:
#     count+=1
#     if i == " ":
#         space+=1


# textRev=text[::-1]

# print(f"number of all characters is :{count}")
# print(f"number of all characters with out spaces is :{count-space}")
# word=text.split(" ")

# for i   in word:
#     count_w+=1

# print(f"number of all words is :{count_w}")


# for i in text : 
#     freq.update({i: freq.get(i,0)+1})


# print (f"Character frequency:{freq}")


# for i in freq.values() :
#     if i > comm:
#         comm=i


# for i,y in freq.items() :
#     if comm==y :
#         commList.append(i)


# print(f"Most common character: {commList}")


# if text==textRev:
#     print("Is palindrome:yes")
# else:
#     print("Is palindrome:no")


# print(f"Reversed:{textRev}")




# answer 4

# def guess():
        
#     print("""
#     Welcome to Number Guessing Game!
#     I'm thinking of a number between 1 and 100.
#     You have 7 attempts.
#     """)


#     guess= random.randint(1,100)

#     attempts=7

#     cou=0


#     while(attempts):
#         user=int(input(f"Attempt {cou+1} - Your guess :").strip().lower())
#         attempts-=1
#         cou+=1
#         if user<guess:
#             print("Too low! Try again.")
#         elif user>guess:
#             print("Too high! Try again.")
#         else:
#             print(f"Congratulations! You guessed it in {cou} attempts!")
#             break
#         if attempts==0 :
#             print("sorry you lose ")
#             print (f"the right num is : {guess}")

# guess()

# choice=input("Play again? (yes/no):").lower().strip()
# if choice=="y" or choice=="yes":
#     guess()
# else:
#     print ("Thanks for playing!")




# answer 5

item={"name":"","price":"","quantity":""}
card={}
def Shopping () :

    while True:

        print("""
                Shopping Cart Menu:
                    1. Add item
                    2. Remove item
                    3. Update quantity
                    4. View cart
                    5. Checkout
                    6. Exit

            """)
        

        choice=input("enter your choice ").lower().strip()

        if choice =="1":
            item_name=input("enter item name :").lower().strip()
            # item.update({"name":f"{item_name}"})
            card["name"]=item_name
            item["name"]=item_name
            price=float(input("enter item price :").lower().strip())
            # item.update({"price":price})
            item["price"]=price
            quantity=int(input("enter item quantity :").lower().strip())
            # item.update({"quantity":quantity})
            item["quantity"]=quantity


            card.update({item_name:item})

        if choice =="2":
            item_name=input("enter item name :").lower().strip()
            item.pop("item")
            card.pop(item_name)

        if choice =="3":
            item_name=input("enter item name :").lower().strip()
            item.update({"item":item_name})

            quantity=int(input("enter item quantity :").lower().strip())
            item.update({"quantity":quantity})

            card.update({"card-items":item})

        if choice =="4":
            # print(f"the cardes are : {items}")
            for i ,y in card.items():
                print(f"{i}{y}")
        if choice =="5":
            print("thanks ")
            return 


        if choice =="6":
            print("thanks ")
            break 




Shopping ()

# print(card.items)
# print(item.items)







# anser 6


# while True:

#     print("""
#     Contact Book Manager
#     1. Add Contact
#     2. View All Contacts
#     3. Search Contact
#     4. Delete Contact
#     5. Update Contact
#     6. Exit
#     """)
#     choose= int(input("Choose  (1-6):"))

#     if choose==1 :
#         with open("aaa.txt","a") as f:
#             name = input("Enter name: ")
#             phone = input("Enter phone: ")
#             email = input("Enter email: ")
#             f.write(f"name:{name}\nphone:{phone}\nemail:{email}\n")
#             f.write("Contact saved!\n")
#     elif choose==2:

#         with open("aaa.txt","r") as f:
#             print("--- All Contacts ---")
#             contacts = f.readlines()
#             for contact in contacts:
#                 print(contact.strip())

#     elif choose==3:
#         with open("aaa.txt","r") as f:
#             name = input("Enter name to search: ")
#             contacts = f.readlines()
#             found = False
#             for contact in contacts:
#                 if f"name:{name}" in contact:
#                     print(contact.strip())
#                     found = True
#             if not found:
#                   print("Contact not found.")

#     elif choose==4:
#         with open("aaa.txt","r") as f:
#             contacts = f.readlines()
#         with open("aaa.txt","w") as f:
#             for contact in contacts:
#                 if f"name:{name}" not in contact:
#                     f.write(contact)
#         print("Contact deleted.")

#     elif choose==5:
#         with open("aaa.txt","w") as f:
#             name = input("Enter name: ")
#             phone = input("Enter phone: ")
#             email = input("Enter email: ")
#             f.write(f"name:{name}\nphone:{phone}\nemail:{email}\n")
#             f.write("Contact saved!")

#     elif choose==6:
#         print("Thanks for using the Contact Book Manager!")
#         break

#     else:
#         print("Invalid choice. Please try again.")





# answer 7






# answer 8

# import csv

# with open('students.csv', newline='') as csvfile:

#     spamreader = csv.reader(csvfile, delimiter=' ')

#     for row in spamreader:

#         print(', '.join(row))






