#Trotro fare calculator
name = str(input("Enter your name: "))
distance = float(input("Enter distance in km: "))
if distance <= 0:
    print("Invalid distance, enter a positive number.")
else:
    fare = distance * 2.5
peak_time = input("Is it peak time? Type yes or no: ")
if peak_time == "yes":
    fare = fare + 10
    print("Peak time charge added")
else:
    print("No peak time charge added")
student = str(input("Are you a student? Type yes or no: "))
if student == "yes":
    student_discount = fare/1.5
    fare = fare-student_discount
    print("Student discount applied")
else:
    print("No student discount applied")
print("TROTRO FARE RECEIPT")
print("Passenger:", name)
print("Distance:", distance, "km")
print("Final fare: GHC",fare)
    
