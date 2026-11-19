options = ["Psychology", "Nursing", "IT", "Educ"]

options_c = {"Mental": "Psychology", "Physical": "Nursing", "Tech": "IT", "Teacher": "Educ"}

print(options[2])
print(options_c["Mental"])

#transversing dictionary
for x, y in options_c.items():
    print("Key is ",x, "--> Value is ", y)