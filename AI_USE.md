I used gemini and lovable.  
The first prompt I gave gemini was: use this code to create a prompt to create a website in Lovable:\#Trotro fare calculator  
name \= str(input("Enter your name: "))  
distance \= float(input("Enter distance in km: "))  
if distance \<= 0:  
print("Invalid distance, enter a positive number.")  
else:  
fare \= distance \* 2.5  
peak\_time \= input("Is it peak time? Type yes or no: ")  
if peak\_time \== "yes":  
fare \= fare \+ 10  
print("Peak time charge added")  
else:  
print("No peak time charge added")  
student \= str(input("Are you a student? Type yes or no: "))  
if student \== "yes":  
student\_discount \= fare/1.5  
fare \= fare-student\_discount  
print("Student discount applied")  
else:  
print("No student discount applied")  
print("TROTRO FARE RECEIPT")  
print("Passenger:", name)  
print("Distance:", distance, "km")  
print("Final fare: GHC",fare)   
Then I copied and pasted this prompt from gemini into lovable: Build a clean, modern, mobile-friendly Trotro Fare Calculator web application using Ghanaian Cedis (GHC).

1\. User Inputs & Validation:

Passenger Name: A text input field for the user's name.

Distance (km): A number input field for distance in kilometers. Add validation so that if the distance is \<= 0 or empty, the app prevents calculation and displays a clear error message: "Invalid distance, enter a positive number."

Peak Time: A clean toggle switch or Yes/No radio button group asking "Is it peak time?"

Student Status: A clean toggle switch or Yes/No radio button group asking "Are you a student?"

A prominent "Calculate Fare" button.

2\. Calculation Logic (Exact Formula):

Base Fare: distance \* 2.5

Peak Time Adjustment: If Peak Time is Yes, add 10 to the fare (fare \= fare \+ 10\) and note "Peak time charge added". If No, keep the fare unchanged and note "No peak time charge added".

Student Discount: If Student is Yes, calculate student\_discount \= fare / 1.5, subtract it from the current fare (fare \= fare \- student\_discount), and note "Student discount applied". If No, keep the fare unchanged and note "No student discount applied".

Format the final fare cleanly to 2 decimal places (e.g., GHC 12.50).

3\. Output — Digital Trotro Fare Receipt:

Once calculated, display a styled digital ticket/receipt card titled "TROTRO FARE RECEIPT"containing:

Passenger: \[Name\]

Distance: \[Distance\] km

Status Badges/Notes: Showing whether peak time charge and student discount were applied or not.

Final Fare: Highlighted clearly in bold as GHC \[Final Fare\].

Include a "Reset / New Calculation" button to clear the form and start over.

4\. Design & Vibe:

Use a vibrant, transit-inspired Ghanaian aesthetic (clean white/dark slate card UI with warm gold/yellow and green accents reminiscent of Accra trotro culture, crisp typography, and responsive layout).

The first prompt was to generate a prompt for lovable to create the app and the second prompt was what was used to create the app.