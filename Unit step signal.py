import numpy as np  # Import NumPy for numerical operations
import matplotlib.pyplot as plt  # Import Matplotlib for plotting graphs

N = int(input("Enter number of samples: "))  # Get number of samples from user

n = np.arange(-N, N+1)  # Generate time samples from -N to N

x = np.concatenate((np.zeros(N), np.ones(N+1)))  # Generate unit step signal values

plt.stem(n, x)  # Plot discrete-time signal

plt.xlabel("Time")  # Label X-axis
plt.ylabel("Amplitude")  # Label Y-axis
plt.title("Unit Step Signal")  # Set graph title

plt.show()  # Display the graph
