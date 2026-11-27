# Exercise 01. Variables and Reassignment

model_name = "ResNet"
epoch = 50
learning_rate = 0.001
previous_epoch = epoch
epoch = 100

print(model_name)
print(epoch)
print(learning_rate)
print(previous_epoch)


# Exercise 02. Built-in Data Types

model_name = "EfficientNet"
epochs = 150
learning_rate = 0.0001
use_pretrained = True
checkpoint_path = None

print(model_name, type(model_name))
print(epochs, type(epochs))
print(learning_rate, type(learning_rate))
print(use_pretrained, type(use_pretrained))
print(checkpoint_path, type(checkpoint_path))


# Exercise 03. Type Conversion

epochs = "100"
batch_size = "32"
learning_rate = "0.001"
accuracy = "0.95"

epochs = int(epochs)
batch_size = int(batch_size)
learning_rate = float(learning_rate)
accuracy = float(accuracy) * 100

print(epochs, type(epochs))
print(batch_size, type(batch_size))
print(learning_rate, type(learning_rate))
print(accuracy, type(accuracy))