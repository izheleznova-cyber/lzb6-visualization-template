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

    # unique seed from username
    seed = sum(ord(c) for c in username)

    np.random.seed(seed)

    # unique experiment ID
    experiment_id = abs(hash(username)) % 10000

    battery_capacity = 90 + seed % 20
    discharge_rate = 0.4 + (seed % 10) * 0.02
    flight_time = 40 + seed % 30

    time = np.linspace(0, flight_time, 120)

    # small random noise to make curves different
    noise = np.random.normal(0, 0.3, size=time.shape)

    battery = battery_capacity - discharge_rate * time + noise

    return time, battery, seed, experiment_id


# ------------------------------------------------
# STEP 2
# First matplotlib plot
# Commit message:
# step2 first matplotlib plot
# ------------------------------------------------

def create_plot(time, battery, seed, experiment_id):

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

    plt.title(f"Drone Battery Discharge Simulation | Experiment {experiment_id}")

    plt.xlabel("Time (minutes)")

    plt.ylabel("Battery level (%)")


# ------------------------------------------------
# STEP 4
# Improve visualization style
# Commit message:
# step4 seaborn style
# ------------------------------------------------

    sns.set_style("whitegrid")

    plt.plot(
        time,
        battery,
        color="blue",
        marker="o",
        markersize=4,
        linewidth=2
    )


# ------------------------------------------------
# STEP 5
# Final visualization
# Add markers and fill under the curve
# Commit message:
# step5 final visualization
# ------------------------------------------------

    plt.fill_between(
        time,
        battery,
        alpha=0.2
    )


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
# Experiment logging
# ------------------------------------------------

def log_experiment(username, experiment_id):

    author = getpass.getuser()
    machine = socket.gethostname()
    timestamp = datetime.datetime.now()

    log_line = f"{timestamp} | student:{username} | pc:{machine} | experiment:{experiment_id}\n"

    with open("experiment_log.txt", "a") as f:
        f.write(log_line)

# ------------------------------------------------
# Main program
# ------------------------------------------------


def main():
    time, battery, seed, experiment_id = generate_data()

    create_plot(time, battery, seed, experiment_id)

    log_experiment(username, experiment_id)


if __name__ == "__main__":
    main()
