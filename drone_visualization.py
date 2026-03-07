"""
Laboratory Work 6
Drone Battery Visualization
"""

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


def generate_data():
    """
    Generate time and battery arrays
    """
    time = np.arange(0, 21, 1)

    battery_capacity = 100
    discharge_rate = 3

    battery = battery_capacity - discharge_rate * time

    return time, battery


def plot_data(time, battery):
    """
    Plot battery discharge
    """

    plt.plot(time, battery)

    plt.title("Drone Battery Discharge")
    plt.xlabel("Time (minutes)")
    plt.ylabel("Battery (%)")

    plt.grid(True)

    plt.savefig("battery_plot.png")
    plt.close()


def main():

    time, battery = generate_data()

    print("Time:", time)
    print("Battery:", battery)

    plot_data(time, battery)


if __name__ == "__main__":
    main()

