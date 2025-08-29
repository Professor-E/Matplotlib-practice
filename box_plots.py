# Categorical Data
# Display categorical data utilizing matplotlib

import matplotlib.pyplot as plt
import numpy as np

def main():
    languages = ['C++', 'C', 'Java', 'Python', 'Assembly']
    votes = [20, 50, 140, 268, 1]

    plt.bar(languages, votes, color='g', align='center', width=0.5, edgecolor='teal', lw=10)
    plt.show()


if __name__ == "__main__":
    main()