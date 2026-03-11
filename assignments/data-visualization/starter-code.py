import matplotlib.pyplot as plt
import numpy as np


def plot_line_and_bar():
    x = np.arange(1, 11)
    y = x ** 2

    plt.figure(figsize=(10, 5))
    plt.subplot(1, 2, 1)
    plt.plot(x, y, marker='o', color='blue', label='y=x^2')
    plt.title('Line Chart')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.legend()

    plt.subplot(1, 2, 2)
    plt.bar(x, y, color='orange')
    plt.title('Bar Chart')
    plt.xlabel('x')
    plt.ylabel('y')

    plt.tight_layout()
    plt.savefig('assignments/data-visualization/basic_charts.png')
    plt.close()


def plot_histogram_boxplot():
    data = np.random.randn(1000)

    plt.figure(figsize=(10, 5))
    plt.subplot(1, 2, 1)
    plt.hist(data, bins=30, color='green', edgecolor='black')
    plt.title('Histogram')

    plt.subplot(1, 2, 2)
    plt.boxplot(data, vert=False)
    plt.title('Boxplot')

    plt.tight_layout()
    plt.savefig('assignments/data-visualization/stats_charts.png')
    plt.close()


if __name__ == '__main__':
    plot_line_and_bar()
    plot_histogram_boxplot()
    print('Data visualization plots saved under assignments/data-visualization/')
