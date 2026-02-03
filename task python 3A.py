contacts = {
    "zyad" : "01006857331",
    "ahmed": "01255544321",
    "osama": "01012345678",
}
print(contacts)
for name in contacts :
    print(name)
name = input("please enter contact name :")    
if name in contacts :
    print("phone number ",contacts[name])
else :
    print("contact not found")    