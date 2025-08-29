# Graphing
# Ask the user input on what x-coordinates and y-coordinates to plot

import matplotlib.pyplot as plt
import numpy as np

def main():
    # Code
    x_data = np.random.random(1000) # Generate 50 floats 0-1 multiplied by 100 to get integers from 0-100
    y_data = np.random.random(1000)

    plt.scatter(x_data, y_data, c='red', marker='*', s=150, alpha=0.3)
    plt.show()


if __name__ == '__main__':
    main()
