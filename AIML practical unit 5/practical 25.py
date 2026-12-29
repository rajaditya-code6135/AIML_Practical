from collections import Counter
data = [    ("Sunny", "Hot", "No"),
            ("Sunny", "Cool", "No"),  
                ("Rainy", "Cool", "Yes"),   
                  ("Rainy", "Hot", "Yes"),    
                  ("Sunny", "Hot", "No"),  
                      ("Rainy", "Cool", "Yes") ] 
test = ("Rainy", "Hot") 
classes = set(row[2] for row in data) 
probabilities = {} 
for category in classes: 
       subset = [row for row in data if row[2] == category]    
       probability = len(subset) / len(data)  
       for i, value in enumerate(test):  
              count = sum(row[i] == value for row in subset)    
              probability *= (count + 1) / (len(subset) + 2)    
              probabilities[category] = probability 
              print("Test Data:", test) 
              print("Probabilities:", probabilities)
              prediction = max(probabilities, key=probabilities.get) 
print("Predicted Class:", prediction)