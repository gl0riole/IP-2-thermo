import numpy as np

Av = 6.022e23  # Avogadro's number
f = 2
m = 4.81e-26   #mass of a particle in kg
kB = 1.38e-23  # Boltzmann constant 

def molecular_volume(T, p):
    return (8.314 * T) / (p * Av)

cube_side = (molecular_volume(298, 10e5))**(1/3) #cube root of the volume of the molecule, to find the length of the side of a cube with that volume
#print(f'the length of the side of a cube with that volume is {cube_side} m')


def velocity_particle(T):
    return np.sqrt((f * kB * T) / m)

velocity = velocity_particle(298)
#print(f'the velocity of a particle at 298 K is {velocity:.2f} m/s')