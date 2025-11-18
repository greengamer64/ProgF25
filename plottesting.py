import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Generate data
x = np.linspace(0, 2 * np.pi, 100)
y = np.sin(x)

# Create figure and axis
fig, ax = plt.subplots()

# Line that will be animated
line, = ax.plot([], [], lw=2)

# Set the limits of the plot
ax.set_xlim(0, 2 * np.pi)
ax.set_ylim(-1, 1)

# Initialize function: this will be called to setup the background
def init():
    line.set_data([], [])
    return line,

# Update function: this will be called at each frame
def update(frame):
    line.set_data(x[:frame], y[:frame])
    return line,

# Create animation
ani = FuncAnimation(fig, update, frames=len(x), init_func=init, interval = 2, blit=True)

ani.save(
    'animation.mp4', 
    writer='ffmpeg',
    fps=30  # Frames per second for the saved file (e.g., 30 fps)
)

# Display the animation
plt.show()

