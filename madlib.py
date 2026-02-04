user=input("Username:")
age=input("Age")
pas=input("Password")
#format of Pass the parameter on
#the print Statement

print("your Age:" + age) # using concatenation operator "+"
print("your name: {}".format(user)) # using Format Function
print(f"your Password: {pas}") # using "f string" method
print(f"your Password: {pas}") # using "f string" method


verb1=input("Verb1:")
verb2=input("Verb2:")
adjective1=input("Adjective1:")
thing =input("Thing:")

madlib=(f" Iam MCA graduate and looking for a job that works on python environment{verb1} and {verb2} \n"
        f" And I am {adjective1} and i had experience in Python {thing} ")

print(madlib)