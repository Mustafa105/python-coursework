# ==========================================
# LECTURE 1: INTRODUCTION & HELLO WORLD
# ==========================================
print("Hello, World!")

# ==========================================
# LECTURE 2: LOGIC
# ==========================================

# Exercise 1: Area of a Circle
r = 7
pi = 3.14
area = pi * (r ** 2)
print(f"Area of circle: {area}")

# Exercise 2: Scalar Dot Product
a = (1, 2, 3)
b = (4, 5, 6)
dot_product = a[0]*b[0] + a[1]*b[1] + a[2]*b[2]
print(f"Scalar product: {dot_product}")

# Exercise 3: Time Duration Converter
seconds = 11458
hours = seconds // 3600
minutes = (seconds % 3600) // 60
secs = seconds % 60
print(f"Converted time: {hours}:{minutes}:{secs}")

# Exercise 3b: Time Duration Converter (interactive version, asks for input)
seconds = int(input("Enter time in seconds: "))

hours = seconds // 3600
minutes = (seconds % 3600) // 60
remaining_seconds = seconds % 60

print(f"{hours}:{minutes}:{remaining_seconds}")

# ==========================================
# LECTURE 3: BASIC OPERATIONS 
# ==========================================
# Exercise 1
a, b = 15, 4
print(f"\nSum: {a + b}, Float Div: {a / b}")

# Exercise 2
sentence = "Python is fun!"
print(f"Upper: {sentence.upper()}, Slice: {sentence[:6]}")

# Exercise 3
numbers = [10, 20, 30, 40, 50]
info = ("Student", 25)
print(f"20 in list? {20 in numbers}, Longest? {len(numbers) > len(info)}")

# Exercise 4
letters = ['a', 'b', 'c', 'd', 'e']
letters_copy = letters.copy()
print(f"Identity Check: {letters is letters_copy}, Reversed: {letters[::-1]}")

# Exercise 5
nested_list = [[1, 2, 3], [4, 5, 6]]
print(f"Second element: {nested_list[0][1]}")
nested_list.append(7)

# ==========================================
# LECTURE 4: MODULES (Geometry Logic)
# ==========================================
import math

def calculate_cylinder_volume(radius, height):
    return float(math.pi * (radius ** 2) * height)

def calculate_sphere_surface_area(radius):
    return float(4 * math.pi * (radius ** 2))

print(f"\nCylinder Volume: {calculate_cylinder_volume(3, 5):.2f}")
print(f"Sphere Area: {calculate_sphere_surface_area(4):.2f}")

# ==========================================
# LECTURE 5: Systems
# ==========================================
library = {"1984": {"Author": "George Orwell", "Year": 1949, "Copies": 5},
    "To Kill a Mockingbird": {"Author": "Harper Lee", "Year": 1960, "Copies": 4}}

def borrow_book(lib, title):
    if title in lib and lib[title]["Copies"] > 0:
        lib[title]["Copies"] -= 1
        return f"Borrowed {title}"
    return "Unavailable"

print(f"\nLibrary Action: {borrow_book(library, '1984')}")

# ==========================================
# LECTURE 6: Numpy
# ==========================================
# 1. Matrix
import numpy as np
A = np.array([[2, 1], [1, 2]])
# 1. random vector
v = np.random.rand(2)

# 2. loop for 100 iterations
for i in range(100):
    # Matrix multiplication
    v_next = np.dot(A, v)
    # Normalize (divide by length)
    v = v_next / np.linalg.norm(v_next)

# 4. Find the eigenvalue
eigenvalue = np.dot(v.T, np.dot(A, v))
print("L6 Dominant Eigenvalue:", round(eigenvalue, 2))
print("L6 Eigenvector:", np.round(v, 2))

# ==========================================
# LECTURE 7: Plotting
# ==========================================
import numpy as np
import matplotlib.pyplot as plt

x_l7 = np.linspace(0, 5, 500)
# 10 different theta values
thetas = np.linspace(0, 2, 10)

plt.figure(figsize=(8, 5))
for t in thetas:
    # Formula: cos(pi * theta * x) * exp(-x)
    y = np.cos(np.pi * t * x_l7) * np.exp(-x_l7)
    plt.plot(x_l7, y, label="theta=" + str(round(t, 2)))

plt.title("Lecture 7: Oscillating Functions")
plt.legend(fontsize='x-small')
plt.show()

# ==========================================
# LECTURE 8: Pricing
# ==========================================
from scipy.stats import lognorm
from scipy.integrate import quad

mu, sigma, beta, n, K = 4, 0.25, 0.99, 10, 40

# Numerical Integration
def g_function(x):
    # Density f(x)
    f = lognorm.pdf(x, sigma, scale=np.exp(mu))
    # Discounted Payoff
    payoff = max(x - K, 0)
    return (beta**n) * payoff * f

price_quad, error = quad(g_function, 0, 400)
print("L8 Option Price (Quad):", round(price_quad, 4))

# 8.3: Monte Carlo with a big sample
M = 10_000_000
# 10 million random stock prices
S_n = lognorm.rvs(sigma, scale=np.exp(mu), size=M)

# payoff for every scenario
all_payoffs = np.maximum(S_n - K, 0)
# Average and discount
price_mc = (beta**n) * np.mean(all_payoffs)
print("L8 Option Price (Monte Carlo):", round(price_mc, 4))

# Final Plotting
x_l8 = np.linspace(0, 400, 500)
y_l8 = []
for val in x_l8:
    y_l8.append(g_function(val))

plt.plot(x_l8, y_l8, color='red')
plt.title("Lecture 8.1: Option Density Function g(x)")
plt.show()