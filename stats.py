import matplotlib.pyplot as plt

# Sample data
data = [7, 8, 5, 6, 7, 10, 12, 15, 14, 18, 22, 25, 28, 30, 35, 40]

# Create box plot
plt.boxplot(data)

# Add labels
plt.title("Box Plot Example")
plt.ylabel("Values")

plt.show()
