
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import PillowWriter
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Slider

# Simulation parameters
g = 9.81
radius = 1
rotations_per_second = 0.5



def calculations():
    global omega, velocity, centripetal_acceleration, water_stays
    # Calculate angular and tangential velocity
    omega = 2 * np.pi * rotations_per_second
    velocity = omega * radius

    # Calculate centripetal acceleration
    centripetal_acceleration = velocity**2 / radius

    # Determine whether water stays contained at the top
    water_stays = centripetal_acceleration >= g

# Set up figure
fig, ax = plt.subplots(figsize=(13, 7))
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.set_aspect("equal")
ax.grid()

ax.set_title("Rotating Bucket Simulation")

# Draw circular path
circle = plt.Circle((0, 0), 1, fill=False,
                    linestyle="--", color="gray")
ax.add_patch(circle)

# Draw center of rotation
ax.plot(0, 0, "ko")

# Bucket and water markers
bucket, = ax.plot([], [], "ks", markersize=15,
                  label="Bucket")
water, = ax.plot([], [], "bo", markersize=8,
                 label="Water")

# Information display
info = ax.text(-1.4, 0.5, "", fontsize=10)

ax.legend(loc="lower right")

# Make a horizontal slider to control the frequency.
axspeed = fig.add_axes((0.1, 0.25, 0.0225, 0.63))
rotation_speed_slider = Slider(
    ax=axspeed,
    label='Rotations Per Second',
    valmin=0.1,
    valmax=10,
    valinit=rotations_per_second,
    orientation='vertical'
)
# Make a horizontal slider to control the frequency.
axrad = fig.add_axes((0.2, 0.25, 0.0225, 0.63))
radius_slider = Slider(
    ax=axrad,
    label='Radius\n(meters)',
    valmin=0.1,
    valmax=10,
    valinit=radius,
    orientation='vertical'
)

def update(frame):
    global rotations_per_second, radius
    rotations_per_second = rotation_speed_slider.val
    radius = radius_slider.val
    calculations()
    # Current angular position
    theta = frame * 0.03

    # Bucket position
    x = 1 * np.sin(theta * velocity)
    y = 1 * np.cos(theta * velocity)

    bucket.set_data([x], [y])

    # Water stays with bucket in this simplified model
    if water_stays:
        water.set_data([x], [y])
        status = "Water remains contained"
    else:
        water.set_data([], [])
        status = "Water cannot maintain contact at top"

    info.set_text(
        f"\nVelocity: {velocity:.2f} m/s\n"
        f"Centripetal acceleration: "
        f"{centripetal_acceleration:.2f} m/s²\n"
        f"Gravity: {g:.2f} m/s²\n"
        f"{status}"
    )

    return bucket, water, info


animation = FuncAnimation(
    fig,
    update,
    frames=210,
    interval=30,
    blit=True
)
#writer = PillowWriter(fps=30)
#animation.save("Bucket_Sim.gif",writer=writer)
#print("saved")
plt.show()
