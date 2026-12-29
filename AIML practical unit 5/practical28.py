from collections import Counter 
training_data = [    (1, "A"), (2, "A"), (3, "A"),    (7, "B"), (8, "B"), (9, "B") ]
testing_data = [(2, "A"), (5, "A"), (8, "B")] 
def predict(x, k):   
 nearest = sorted(training_data, key=lambda item: abs(item[0] - x))[:k]  
 labels = [item[1] for item in nearest]
 return Counter(labels).most_common(1)[0][0]


for k in [1, 3, 5]:    train_correct = sum(predict(x, k) == y for x, y in training_data)
test_correct = sum(predict(x, k) == y for x, y in testing_data) 
train_accuracy = train_correct / len(training_data) * 100
test_accuracy = test_correct / len(testing_data) * 100   
print("\nk =", k)   
print("Training Accuracy:", train_accuracy, "%")    
print("Testing Accuracy:", test_accuracy, "%")