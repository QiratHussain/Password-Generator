import random
#store raw data
letters=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
small= [i.upper() for i in letters]
letters.extend(small)
numbers= [i for i in range(10)]
symbols= ['!','@','$','#','&','%','_','-','*']

#collect user choices
no_letters= int(input("How many letters do you want in your password?\n"))
no_numbers= int(input("How many numbers do you want in your password?\n"))
no_symbols= int(input("How many symbols do you want in your password?\n"))

#generate random characters
password_list=[]
for i in range(no_letters):
    password_list.append(random.choice(letters))
for i in range(no_numbers):
    password_list.append(str(random.choice(numbers)))
for i in range(no_symbols):
    password_list.append(random.choice(symbols))

#shuffle
random.shuffle(password_list)
#make string
password= "".join(password_list)

print(f"Your password is: {password}")