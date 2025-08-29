# Box and Whisker Plots
# Create box and whisker plots with maximium and minimums utilizing matplotlib

import matplotlib.pyplot as plt
import numpy as np

def main():
    # Code
    heights = np.random.normal(172, 8, 800)
    
    plt.boxplot(heights)
    plt.show()

    first = np.linspace(0, 10, 25)
    second = np.linspace(10, 200, 25)
    third = np.linspace(200, 210, 25)
    fourth = np.linspace(210, 230, 25)

    data = np.concatenate((first, second, third, fourth))

    plt.boxplot(data)
    plt.show()


if __name__ == "__main__":
    main()