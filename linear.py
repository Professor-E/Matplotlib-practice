# Linear Graphs
# Create linear graphs utilizing numpy and matplotlib

import matplotlib.pyplot as plt
import numpy as np

def main():
    years = [2006 + x for x in range(16)]
    weights = [80, 83, 84, 85, 86, 82, 81, 79, 83, 80, 82, 82, 83, 81, 80, 79]
    plt.plot(years, weights, c='r', lw=3, linestyle='--') # Years utilized as x_coord, and weights utilized as y_coord
    plt.scatter(years, weights, c='g')
    plt.show()


if __name__ == "__main__":
    main()