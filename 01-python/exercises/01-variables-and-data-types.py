# Keep the previous epoch count before changing it.
model_name = "ResNet"
epoch = 50
learning_rate = 0.001
previous_epoch = epoch
epoch = 100

print(model_name)
print(epoch)
print(learning_rate)
print(previous_epoch)


# Convert settings and an accuracy ratio from strings.
epochs = "100"
batch_size = "32"
learning_rate = "0.001"
accuracy = "0.95"

epochs = int(epochs)
batch_size = int(batch_size)
learning_rate = float(learning_rate)
accuracy = float(accuracy) * 100

print(epochs)
print(batch_size)
print(learning_rate)
print(accuracy, type(accuracy))


# Convert and adjust numeric training settings.
model_name = "ResNet50"
epochs = "80"
batch_size = "16"
learning_rate = "0.0005"

epochs = int(epochs) + 20
batch_size = int(batch_size) * 2
learning_rate = float(learning_rate) / 2

print(model_name)
print(epochs)
print(batch_size)
print(learning_rate)


# Calculate one model's accuracy and check its passing threshold.
total_images = "200"
correct_predictions = "176"
model_name = "EfficientNet"

total_images = int(total_images)
correct_predictions = int(correct_predictions)
incorrect_predictions = total_images - correct_predictions
accuracy = correct_predictions / total_images
accuracy_percent = accuracy * 100
is_passed = accuracy_percent >= 90

print(model_name)
print(total_images)
print(correct_predictions)
print(incorrect_predictions)
print(accuracy)
print(accuracy_percent)
print(is_passed)


# Fix string arithmetic and convert an accuracy ratio to a percentage.
model = "YOLO11"
epochs = "100"
learning_rate = "0.001"
accuracy = 0.92

total_epochs = int(epochs) + 50
new_learning_rate = float(learning_rate) / 2
accuracy_percent = accuracy * 100

print(model)
print(total_epochs)
print(new_learning_rate)
print(accuracy_percent)
