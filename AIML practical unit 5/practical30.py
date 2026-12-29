print("Loan Approval System") 
income = float(input("Enter monthly income: "))
credit_score = int(input("Enter credit score: "))
loan = input("Do you have an existing loan? (yes/no): ").lower()
if income >= 25000 and credit_score >= 650 and loan == "no":    
    print("Loan Status: Approved")
else:    
      print("Loan Status: Not Approved")
      TP, TN, FP, FN = 8, 7, 2, 3 
      precision = TP / (TP + FP)
      recall = TP / (TP + FN) 
      f1_score = 2 * precision * recall / (precision + recall) if precision + recall else 0 
      print("\nEvaluation Results")
      print("Precision:", round(precision, 2)) 
      print("Recall:", round(recall, 2)) 
      print("F1 Score:", round(f1_score, 2))