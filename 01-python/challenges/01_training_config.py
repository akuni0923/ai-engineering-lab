model_name = "ResNet50"
epochs = "80"
batch_size = "16"
learning_rate = "0.0005"

epochs = int(epochs) + 20
batch_size = int(batch_size) * 2
learning_rate = float(learning_rate) / 2

print(model_name, type(model_name))
print(epochs, type(epochs))
print(batch_size, type(batch_size))
print(learning_rate, type(learning_rate))