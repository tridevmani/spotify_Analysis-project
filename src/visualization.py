import matplotlib.pyplot as plt
import os

def save_plots(df):
    output = "outputs/plots"

    # Create folder if not exists
    os.makedirs(output, exist_ok=True)

    # Plot 1
    plt.figure()
    plt.hist(df['popularity'], bins=30)
    plt.title("Popularity Distribution")
    plt.savefig(f"{output}/popularity.png")
    plt.close()

    # Plot 2
    plt.figure()
    plt.scatter(df['energy'], df['danceability'])
    plt.title("Energy vs Danceability")
    plt.savefig(f"{output}/energy_dance.png")
    plt.close()