fname = "Monis"
lname = "Ahmed"
age = 22
 
print(fname+" " + lname+ "", age)

new_fname = input("Enter new first name")
new_lname = input("Enter new last name")
new_age = input("Enter new age")

def checkUser(fname_new, lname_new):
    if fname == fname_new and lname == lname_new:
        print("Successfully login")

print(checkUser(new_fname, new_lname))