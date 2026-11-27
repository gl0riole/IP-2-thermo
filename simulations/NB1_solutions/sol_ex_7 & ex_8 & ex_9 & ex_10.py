# Importeren van libraries
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Maken van de class
class ParticleClass:
    def __init__(self, m, v, r, R):
        self.m = m                         
        self.v = np.array(v, dtype=float)  
        self.r = np.array(r, dtype=float)  
        self.R = R

    def update_position(self):
        self.r += self.v * dt

    def update_velocity(self, a):
        self.v[1] += a * dt

a = -9.81
dt = 0.1         # time step
num_steps = 500  # number of time steps
particle = ParticleClass(m=1.0, v=[5.0, 0], r=[0.0, 0.0],R=1.0)  #verander particle.v[1] == 3.0


fig, ax = plt.subplots()
ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)
ax.set_aspect('equal')
ax.set_title("Particle Animation")
ax.set_xlabel("x")
ax.set_ylabel("y")

# Create the particle as a red dot
dot, = ax.plot([], [], 'ro', markersize=10)

# Initialization function for animation
def init():
    dot.set_data([], [])
    return dot,


xmin, xmax = -10, 10
ymin, ymax = -10, 10


# Update function for teleport
def update(frame):
    particle.update_position()
    
    particle.r[0] = xmin + (particle.r[0] - xmin) % (xmax - xmin)
    particle.r[1] = ymin + (particle.r[1] - ymin) % (ymax - ymin)

    dot.set_data([particle.r[0]], [particle.r[1]])
    return dot,


# Update function for hardbound
def update(frame):
    particle.update_position()
    particle.update_velocity(a)

    if particle.r[0] >= xmax:
        particle.r[0] = xmax
        particle.v[0] = - particle.v[0]

    elif particle.r[0] <= xmin:
        particle.r[0] = xmin
        particle.v[0] = - particle.v[0]

    if particle.r[1] >= ymax:
            particle.r[1] = ymax
            particle.v[1] = - particle.v[1]
    
    elif particle.r[1] <= ymin:
        particle.r[1] = ymin
        particle.v[1] = - particle.v[1]
    

    dot.set_data([particle.r[0]], [particle.r[1]])
    return dot,

# Create animation
ani = FuncAnimation(fig, update, frames=range(200), init_func=init, blit=True, interval=50)

plt.show()

