# Password Checker with 3 Attempts
# Author: Umar

correct_pass = "python123"   # Step 1: Set correct password

for i in range(3):           # Step 2: Allow 3 attempts
    user_pass = input("Enter password: ")  # Step 3: Ask for password
    
    if correct_pass == user_pass:          # Step 4: Check password
        print("Access Granted")
        break
    else:
        print("Wrong! Try again ")

# Step 5: If all attempts fail
else:
    print("Too many attempts. Access locked")
