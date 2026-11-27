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



