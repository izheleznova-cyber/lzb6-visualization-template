"""
Laboratory Work 6
Drone Data Visualization

Goal:
Learn how to visualize engineering data using:
NumPy, Matplotlib, Seaborn

Each student runs an individual drone experiment.
Parameters are generated automatically from GitHub username.
"""

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

import datetime
import getpass
import socket


# ------------------------------------------------
# STEP 0
# Write your GitHub username here
# ------------------------------------------------

username = "your_github_username"


# ------------------------------------------------
# STEP 1
# Generate simulation data
# Commit message:
# step1 generate simulation data
# ------------------------------------------------

def generate_data():

    seed = sum(ord(c) for c in username)

    np.random.seed(seed)

    battery_capacity = 90 + seed % 20
    discharge_rate = 0.4 + (seed % 10) * 0.02
    flight_time = 40 + seed % 30

    time = np.linspace(0, flight_time, 120)

    battery = battery_capacity - discharge_rate * time

    return time, battery, seed


# ------------------------------------------------
# STEP 2
# First matplotlib plot
# Commit message:
# step2 first matplotlib plot
# ------------------------------------------------

def create_plot(time, battery, seed):

    sns.set_style("darkgrid")

    plt.figure(figsize=(8,5))

    plt.plot(time, battery)

    plt.grid(True)


# ------------------------------------------------
# STEP 3
# Improve the plot
# Add:
# title
# axis labels
# Commit message:
# step3 improve plot labels
# ------------------------------------------------

    # TODO:
    # add title
    # add axis labels



# ------------------------------------------------
# STEP 4
# Improve visualization style
# Commit message:
# step4 seaborn style
# ------------------------------------------------

    # TODO:
    # change seaborn style
    # experiment with colors



# ------------------------------------------------
# STEP 5
# Final visualization
# Add markers and fill under the curve
# Commit message:
# step5 final visualization
# ------------------------------------------------

    # TODO:
    # add markers
    # fill area under curve



# ------------------------------------------------
# Experiment signature
# Shows who executed the experiment
# ------------------------------------------------

    author = getpass.getuser()
    machine = socket.gethostname()
    timestamp = datetime.datetime.now()

    signature = f"user:{username} | pc:{machine} | time:{timestamp}"

    plt.text(
        0.02,
        0.02,
        signature,
        transform=plt.gca().transAxes,
        fontsize=8,
        color="gray"
    )


# ------------------------------------------------
# Save experiment result
# ------------------------------------------------

    plt.savefig("battery_plot.png")
    plt.close()


# ------------------------------------------------
# Main program
# ------------------------------------------------

def main():

    time, battery, seed = generate_data()

    create_plot(time, battery, seed)


if __name__ == "__main__":
    main()

