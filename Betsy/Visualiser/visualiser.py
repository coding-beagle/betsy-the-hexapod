from typing import Any

import numpy as np
from scipy.spatial.transform import Rotation as R

import matplotlib.pyplot as plt


def plot_line_segment_with_coordinates(
    axes_to_plot: Any,
    color: str,
    origin: tuple[float, float, float],
    end_pos: tuple[float, float, float],
) -> None:
    """Plot a line segment onto axes via
    an origin coordinate and end position coordinate.

    Args:
        axes_to_plot (Any): Axes
        color (str): Format for line segment
        origin (tuple[float, float, float]): tuple of X, Y, Z
        end_pos (tuple[float, float, float]): tuple of X, Y, Z
    """
    x_axis = [origin[0], end_pos[0]]
    y_axis = [origin[1], end_pos[1]]
    z_axis = [origin[2], end_pos[2]]

    axes_to_plot.plot3D(x_axis, y_axis, z_axis, color)


def plot_leg_segment_with_angle(
    axes_to_plot: Any,
    color: str,
    origin: tuple[float, float, float],
    length: float,
    angle: tuple[float, float, float],
) -> None:
    """Plot a leg segment with a fixed length originating from a specific angle

    E.g. a line with length 1.0 at 0.0, 0.0, 0.0 at an angle of (0,0,0) will
    produce a straight line upwards

    Args:
        axes_to_plot (Any): Axes
        color (str): Format for line segment
        origin (tuple[float, float, float]): tuple of X, Y, Z
        length (float): length of leg segment
        angle (tuple[float, float, float]): tuple of X angle in degrees, Y angle, Z angle
    """

    unit_vector = np.array([0.0, 0.0, 1.0])

    combined_rotation = R.from_euler("xyz", angle, degrees=True)

    direction_vector = combined_rotation.apply(unit_vector)

    scaled_vector = direction_vector * length

    endpoint = np.array(origin) + scaled_vector

    endpoint_clean = np.where(
        np.abs(endpoint) < 1e-10, 0, endpoint
    )  # fight precision error

    plot_line_segment_with_coordinates(
        axes_to_plot, color, origin, tuple(endpoint_clean)
    )


fig = plt.figure()
ax = plt.axes(projection="3d")

# plot_line_segment_with_coordinates(ax, "Blue", (0.0, 1.0, 1.0), (0.5, 1.5, 3.0))
# plot_line_segment_with_coordinates(ax, "Green", (0.5, 1.5, 3.0), (3.0, 1.0, 3.0))

plot_leg_segment_with_angle(ax, "Blue", (0.0, 0.0, 0.0), 1.0, (90.0, 0.0, 0.0))

ax.set_title("3D Line Plot")
plt.show()
