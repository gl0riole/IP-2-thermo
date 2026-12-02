# Maken van de class met versnelling
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

class ParticleClass:
    def __init__(self, m, v, r, R):
        self.m = m                  
        self.v = np.array(v, dtype=float)  
        self.r = np.array(r, dtype=float)  
        self.R = R  

    def update_position(self):
        self.r += self.v * dt + 1/2 * a * dt**2  
    
    def update_velocity(self, a):
        self.v += a*dt

# Simulation parameters
dt = 0.1         
num_steps = 500
particles = []  

for i in range(2):
    particle = ParticleClass(m=1.0, v=[0, 0], r=[0.0, 0.0],R=1.0)
    particles.append(particle)  

particle_1 = particles[0]
particle_2 = particles[1]
particle_1.v = np.array([4, 0], dtype=float)
a = np.array([0.0, -5.0], dtype=float)

track_x = [[] for _ in particles]
track_y = [[] for _ in particles]

# creeeren van de plot en de assen
fig, ax = plt.subplots()
ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)
ax.set_aspect('equal')
ax.set_title("Particle Animation")
ax.set_xlabel("x")
ax.set_ylabel("y")

track_line = [] 
for particle in particles:
    line, = ax.plot([], [], lw=2)
    track_line.append(line)

# creeeren van ons rode deeltje
dot_1, = ax.plot([], [], 'ro', markersize=10);
dot_2, = ax.plot([], [], 'go', markersize=10);

# initializeren van onze functie voor de animatie
def init():
    dot_1.set_data([], [])
    dot_2.set_data([], [])
    return dot_1, dot_2

# Update function for each frame
def update(frame):
    for i, particle in enumerate(particles):
        particle.update_position()
        particle.update_velocity(a)

        if particle.r[0]**2>100: # Check if particle is outside the bounds, np.abs could be used but is slower
            particle.v[0] = -particle.v[0]
        if particle.r[1]**2>100: # Check if particle is outside the bounds, np.abs could be used but is slower
            particle.v[1] = -particle.v[1]

        track_x[i].append(particle.r[0])
        track_y[i].append(particle.r[1])
        track_line[i].set_data(track_x[i], track_y[i])
    
    dot_1.set_data([particle_1.r[0]], [particle_1.r[1]])
    dot_2.set_data([particle_2.r[0]], [particle_2.r[1]])

    return dot_1, dot_2, *track_line,

# Create animation
ani = FuncAnimation(fig, update, frames=range(200), init_func=init, blit=True, interval=50)

plt.show()

