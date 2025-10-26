def factorail(number):
  res = 1
  for i in range(1,number + 1):
    res =res * i
  return res 
n =int(input("Enter your Number : "))
print(factorail(n))

def prime_Number (number):
  if number < 2:
    return "not Prime"
  for i in range(2,number):
    if(number % i == 0 ):
      return "Not Prime"
  else:
    return "Prime"
number = int(input("Enter Your Number : "))
print(prime_Number(number))


def vowel_count(str):
  a=''
  for i in range(0,str + 1):
    print(i)
    a=a + i
str = input("Enter a str : ").lower()
print(vowel_count(str))



word = input("Enter a word: ").lower()
max_vowel = None
max_count = 0
for v in "aeiou":
    count = word.count(v)
    if count > max_count:
        max_vowel = v
        max_count = count
if max_vowel:
    print("Maximum vowel:", max_vowel, "Count:", max_count)
else:
    print("No vowel found")


def vo(word):
  max_vowel =None
  max_count=0
  for v in "aeiou":
    count=word.count(v)
    print(count)
    if count > max_count:
      max_count=count
      max_vowel=v
  if max_vowel:
    return "Maximum vowel:", max_vowel ,"Count:", max_count

word = input("Enter a word: ").lower()
print(vo(word))
  
      




