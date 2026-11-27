import numpy as np
import matplotlib.pyplot as plt

# Helper function for drawing circles
def PlotCircle(xM, yM, rC, Col, LW, ax=None):

    if ax is None:
        ax = plt.gca()

    u = np.linspace(0, 360, 360)

    Nmax = int(np.floor(30 / rC + 0.5))
    if Nmax > 100:
        Nmax = 100

    for k in range(1, Nmax + 1):
        nx = rC * k * np.cos(np.deg2rad(u)) / Nmax + xM
        ny = rC * k * np.sin(np.deg2rad(u)) / Nmax + yM

        ax.plot(nx, ny, linewidth=LW, color=Col)

# Test visualization
if __name__ == "__main__":

    # Test parameters
    xM = 0.0
    yM = 0.0
    rC = 5.0
    Col = "blue"
    LW = 1.5

    # Create figure
    fig, ax = plt.subplots(figsize=(6, 6))

    # Draw circle
    PlotCircle(xM, yM, rC, Col, LW, ax=ax)

    # Configure plot
    ax.set_aspect("equal", adjustable="box")
    ax.set_title("PlotCircle - Test Visualization")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True)
    ax.set_xlim(xM - rC - 1, xM + rC + 1)
    ax.set_ylim(yM - rC - 1, yM + rC + 1)

    plt.tight_layout()
    plt.show()
