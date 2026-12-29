import math 
data = [10, 20, 30, 40, 50] 
minimum = min(data) 
maximum = max(data)
min_max = [(x - minimum) / (maximum - minimum) for x in data]
mean = sum(data) / len(data) 
variance = sum((x - mean) ** 2 for x in data) / len(data) 
std = math.sqrt(variance)
standardized = [(x - mean) / std for x in data]
print("Original Data:", data) 
print("Min-Max Scaling:", min_max) 
print("Standardization:", standardized)