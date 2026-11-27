model = "YOLO11"
epochs = "100"
learning_rate = "0.001"
accuracy = 0.92

total_epochs = int(epochs) + 50
new_learning_rate = float(learning_rate) / 2
accuracy_percent = accuracy * 100

print(model, type(model))
print(total_epochs)
print(new_learning_rate)
print(accuracy_percent)