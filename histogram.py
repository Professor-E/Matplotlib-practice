# Histogram Data
# Display a histogram utilizing matplotlib

import matplotlib.pyplot as plt
import numpy as np

def main(): 
    # Code
    ages = np.random.normal(20, 1.5, 1000) # Normal distribution with 100 samples with a mean of 20 and a stdev of 1.5
    ages = ["hello", "nice"]
    print(ages)

    plt.hist(ages,
             cumulative=False,
             color='green')
    plt.show()


if __name__ == "__main__":
    main()