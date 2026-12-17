import random
import string

length = int(input("Password Length: "))
chars = string.ascii_letters + string.digits + string.punctuation
password = "".join(random.choice(chars) for i in range(length))
print("Your Password:", password)
