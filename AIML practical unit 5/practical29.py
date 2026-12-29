print("Confusion Matrix")
TP = int(input("Enter True Positive: ")) 
TN = int(input("Enter True Negative: "))
FP = int(input("Enter False Positive: ")) 
FN = int(input("Enter False Negative: ")) 
total = TP + TN + FP + FN
accuracy = (TP + TN) / total * 100 if total > 0 else 0 
print("\nConfusion Matrix")
print("TP:", TP, "FP:", FP) 
print("FN:", FN, "TN:", TN)
print("\nAccuracy:", round(accuracy, 2), "%")