# Pie Chart
# Create a pie chart utilizing matplotlib

import matplotlib.pyplot as plt
import numpy as np

def main():
    languages = ['Python', 'Java', 'C++', 'C', 'Assembly']
    votes = [14, 20, 45, 4, 28]
    explodes = [0.3, 0, 0, 0, 0]

    plt.pie(votes, labels=languages, explode=explodes,autopct='%.2f%%', pctdistance=0.8, startangle=90)
    plt.show()


if __name__ == "__main__":
    main()