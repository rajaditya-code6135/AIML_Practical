print("Student Exam Performance Prediction") 
attendance = float(input("Enter attendance percentage: "))
marks = float(input("Enter internal marks out of 100: ")) 
if attendance >= 75 and marks >= 40: 
    print("Prediction: Likely to Pass") 
elif attendance >= 75 or marks >= 40: 
       print("Prediction: Needs Improvement")