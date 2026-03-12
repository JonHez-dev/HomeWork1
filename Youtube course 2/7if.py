#if = do some code only if some consition is true
#else do something else

age = int(input("Enter you age: "))

if age >= 18:
    print("you are now signed up!")
elif age < 0:
    print("You haven't been born yet!")
elif age > 100:
    print("You are too old")
else: print("You must be older than 18")