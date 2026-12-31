"""Concentric outlines from PlotCircle.m, Fingerübungen der Physik (Kaschke & Cartarius)."""

import numpy as np


def plot_circle(ax, x, y, radius, color, linewidth):
    """Draw nested circles about (x, y), using the radius in plot coordinates."""
    # For positive radii, half-integers round up in the original ring count.
    count = min(int(np.floor(30 / radius + 0.5)), 100)
    angle = np.deg2rad(np.linspace(0, 360, 360))
    radii = radius * np.arange(1, count + 1) / count
    ax.plot(
        x + np.cos(angle[:, None]) * radii,
        y + np.sin(angle[:, None]) * radii,
        color=color,
        linewidth=linewidth,
    )
