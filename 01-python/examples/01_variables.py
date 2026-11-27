# Unit 01. Variables and Data Types

# 1. Variables and Object References
x = 10
y = x
x = 20

print(x)
print(y)


# 2. Dynamic Typing
value = 100
print(value, type(value))

value = "Python"
print(value, type(value))

value = 3.14
print(value, type(value))


# 3. Built-in Data Types
print(type(100))
print(type(0.001))
print(type("Python"))
print(type(True))
print(type(None))


# 4. Type Conversion
value = "100"

print(int(value))
print(type(value))

value = int(value)

print(value)
print(type(value))


# 5. Truthy and Falsy
print(bool(0))
print(bool(1))
print(bool("False"))
print(bool(""))
print(bool(None))


# 6. Equality and Identity
print(100 == 100.0)
print(100 == "100")
print(None == False)
print(None is None)


# 7. Floating-point Error
import math

print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))


# 8. Percentage Conversion
accuracy = 0.95
accuracy_percent = accuracy * 100

print(str(accuracy_percent) + "%")