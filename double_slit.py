
alyssa c <alyssacosa123@gmail.com>
3:20 PM (0 minutes ago)
to me

import numpy as np
import matplotlib.pyplot as plt

# Parameters
wavelength = 500e-9 # 500 nm (light)
slit_distance = 0.0001 # distance between slits (m)
screen_distance = 1 # distance to screen (m)

# Screen coordinates
x = np.linspace(-0.01, 0.01, 1000)

# Interference pattern
k = 2 * np.pi / wavelength
beta = (k * slit_distance * x) / (2 * screen_distance)
intensity = np.cos(beta)**2

# Plot
plt.plot(x, intensity)
plt.title("Double Slit Interference Pattern")
plt.xlabel("Position on screen (m)")
plt.ylabel("Intensity")
plt.show()
