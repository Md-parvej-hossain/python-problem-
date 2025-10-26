numebr =[34,56,43,34,56,23,45]
maxmum=max(numebr)
minimum=min(numebr)
print(maxmum,minimum)

maximum =numebr[0]
minimum=numebr[0]

for i in numebr:
    if i > maximum:
        maximum=i
    if i< minimum:
        minimum=i

print(maximum)
print(minimum)
sum =0
for i in numebr:
    sum += i

print(sum)


name ="Hello Parvej"
for i in name:
    print(i)



for i in range(5):
    print(i)

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)


# provlem 1:

i=0
sum=0
while i<=100:
    sum=sum+i
    i=i+1
print(sum)

#provlem 2 :

num =int(input("Enter Your Number :"))
for i in range(1,11):
    print(num, "*" ,i, "=" ,num*i )

i=1
while i<=10:
    print(num, "*" ,i, "=" ,num*i )
    i+=1

for i in range(1,100):
  if(i % 3 ==0 and i % 5!=0):
    print(i)

list =[13,34,19,28,46,61,73,49,1,31,4,7,91,58,52,82,70,43,88,55,97,16,22,25,79,85,40,64,94,67,37]

s=[]
i=0
while i<len(list):
    if(list[i]<50):
     s.append(list[i])
    i = i+1
print(s)

for i in list:
    if(i<50):
        s.append(i)

print(s)

list =[45,45,3,2,5,4,3,45,67,89,87,65,4,3,34,5,67,8,86,3]
m=[]
i=0
while i<len(list):
    if(list[i]!=m[i]):
     m.append(list[i])  #err
    i = i+1
print(m)


# items = [1, 2, 2, 3, 4, 4, 5]   # একটা list যেখানে duplicate values আছে
# unique_items = []               # খালি list বানালাম, যাতে duplicate ছাড়া values রাখব
#
# for i in items:                 # items list এর প্রতিটা element নিয়ে loop শুরু
#     if i not in unique_items:   # যদি elementটি unique_items list এ না থাকে
#         unique_items.append(i)  # তাহলে তাকে unique_items list এ যোগ করো
#
# print(unique_items)             # শেষ পর্যন্ত unique_items list প্রিন্ট করো





listItem =[2,2,2,4,4,4,6,6,6,8,8,9,9,9,3,3,3,3,3,6,6,6,6,6]
m=[]
for i in listItem:
    if i not in m:
        m.append(i)
print(m)



user =int(input("Enter your size:"))
for i in range(user):
    for j in range(user):
        print("*",end=" ")
    print()

i=0
while i<user:
    print("*"*user)
    i=i+1


def hello():
    return "i am a p"

print(hello())


def my_Name(name):
  return "Hello " + name

print(my_Name("Parvej"))

a=int(input("num 1 :"))
b=int(input("num 2 :"))
def calcolation(a,b):
  add = a + b
  sub = a - b
  multi = a * b
  divi = a / b
  return add ,sub, multi, divi

print(calcolation(a,b))

x=int(input("num 1 :"))
def func(x):
 return 2*x
print(func(x))


a = int(input("num 1 :"))
b = int(input("num 2 :"))

add = a + b
sub = a - b
multi = a * b
divi = a / b


def odd_Evnt(user):
    if (user % 2 == 0):
        return (f"{user} number is Even")
    else:
        return (f"{user} number is odd")

print(odd_Evnt(a))
print(odd_Evnt(b))
print(odd_Evnt(add))
print(odd_Evnt(sub))
print(odd_Evnt(multi))
print(odd_Evnt(divi))











# odd and event number

number =int(input("Enter Your Number: "))
if number % 2 == 0:
    print("This Number is Event")
else:
    print("This number is Odd")


# factorial number find

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)
print(factorial(4))


# palidrome chack korar programm


text =input("Enter your input :")
if text == text[::-1]:
    print ("Palidrome")
else:
    print("Not Palidrome")


# sumotion bair kora

num =int(input("Enter Your Number : "))
total =sum(int(digit) for digit in str(num))
print(total)


def lergiht_Value(a,b,c):
    if(a>b and a>c):
        return (f"Larest value {a}")
    elif(b>c and b>a):
        return (f"Larest value {b}")
    else:
        return (f"Larest value {c}")

a = int(input("num 1 :"))
b = int(input("num 2 :"))
c = int(input("num 3 :"))
print(lergiht_Value(a,b,c))

a = int(input("num 1 :"))
b = int(input("num 2 :"))
c = int(input("num 3 :"))
def mine(a,b,c):
  minemim = f"minmum value {min(a,b,c)}"
  return minemim
print(mine(a,b,c))

a = int(input("num 1 :"))
b = int(input("num 2 :"))
c = int(input("num 3 :"))
def mine(a,b,c):
  minemim = f"min value {min(a,b,c)}"
  return minemim
print(mine(a,b,c))


def ract(l,w):
    return f"ract ares {l*w}"
L=int(input("Enter the length of the list: "))
w=int(input("Enter the width of the list: "))
print (ract(L,w))







def count_Vowel(v):
    count = 0
    for i in v:
        if (i in "aeiou"):
            count = count + 1
    return count
v=(input("Enter your world ")).lower()
print(count_Vowel(v))

# Read input
a = int(input("Enter a Number :"))
sum =0
for i in range(a):
    sum += i
print(sum)


def sum(a):
    sum=0
    for i in range(a):
        sum += i
    print(sum)
a = int(input("Enter a Number :"))
sum(a)

b = int(input())

# Integer division
print(a // b)

# Float division
print(a / b)







def count_world(sent):
  largast_world = ""
  res =sent.split()
  for i in res:
      if(len(i) > len(largast_world)):
          largast_world = i
  # print(res)
  print(largast_world)
  # print(len(res))

sentnce =input("Enter a sntance :")
count_world(sentnce)







def odd_event(user):
    odd_count=0
    event_count=0
    for i in user:
        d=int(i)
        if d % 2 == 0:
            event_count += 1
        elif d % 2 != 0:
            odd_count += 1
        else:
            print("Not odd Event Number")

    # print(f"event count {event_count}")
    # print(f"odd count {odd_count}")

    return odd_count,event_count


user =input("Enter a number :")
ocec=odd_event(user)
print(type(ocec))
print(f"odd: {ocec[0]}")
print(f"even: {ocec[1]}")




def prine_Number(number):
  if(number * number % 2!=0):
    return True
  else:
    return False
number =int(input("Enter Your Number : "))
print (prine_Number(number))
    



def prine_Number(number):
  if(number * number % 2!=0):
    print( "This is Prime Number")
  else:
    print ("This is not prime number")
number =int(input("Enter Your Number : "))
prine_Number(number)


def crecter(letter):
  if letter >= "a" and letter <= "z" :
    return "Lower case"
  elif letter >= "A" and letter <= "Z" :
    return "Upper case"
  else:
    return "Nothing"
  
letter =input("Enter a Letter :")
print(crecter(letter))

def function_Name(latter):
  if latter >= "a" and latter <= "z":
    if latter in "aeiouAEIOU":
      return "Voale"
    else:
      return "Consonant"
  else:
    return "Nothing"

letter =input("Enter a Letter : ")
print(function_Name(letter))

def prine_Number(number):
  print( "This is Prime Number") if (number * number % 2!=0) else print ("This is not prime number")
number =int(input("Enter Your Number : "))
prine_Number(number)


# Bigst Woald 

def bog_Woard(word):
  w=word.split()
  big=""
  for i in w:
      if len(i) > len(w):
         big = i
  return(big)
world = input("Enter Your Number : ")
print(bog_Woard(world))


def count_world(sent):
  largast_world = ""
  res =sent.split()
  for i in res:
      if(len(i) > len(largast_world)):
          largast_world = i
  # print(res)
  print(largast_world)
  # print(len(res))

sentnce =input("Enter a sntance :")
count_world(sentnce)




def prime_Number (number):
    prime=[]
    if number<2:
        return "Number is not a prime number"
    for i in range(2,number):
        if number % i == 0:
            return "Number is not a prime number"
    else:
        prime.append(number)
        print(prime)
        return "Number is a prime number"
number = int(input("Enter Your Number : "))
print(prime_Number(number))






