#!/usr/bin/env python3
import sys
import numpy as np
import matplotlib.pyplot as plt
from pyLCIO import IOIMPL

def plot_truth_angles(filename, collection_name="MCParticle"):
    reader = IOIMPL.LCFactory.getInstance().createLCReader()
    reader.open(filename)

    theta_list = []
    phi_list = []

    for event in reader:
        if collection_name not in event.getCollectionNames():
            continue

        if len(theta_list) > 25000:
            break

        col = event.getCollection(collection_name)
        for particle in col:
            momentum = particle.getMomentum()  # returns a list/tuple of 3 floats
            px, py, pz = momentum[0], momentum[1], momentum[2]
            p = np.sqrt(px**2 + py**2 + pz**2)
            if p == 0:
                continue

            theta = np.arccos(pz / p)        # polar angle (0 = along +z)
            phi   = np.arctan2(py, px)       # azimuthal angle (-pi..pi)

            theta_list.append(theta)
            phi_list.append(phi)

    reader.close()

    # Convert to numpy arrays
    theta_array = np.array(theta_list)
    phi_array   = np.array(phi_list)

    # --- Plot polar angle distribution ---
    plt.figure(figsize=(6,4))
    plt.hist(theta_array, bins=50, range=(np.min(theta_array), np.max(theta_array)),
             histtype='step', color='blue', density=True)
    plt.xlabel("θ [rad]")
    plt.ylabel("Number of particles")
    plt.title(f"Polar angle distribution ({collection_name})")
    plt.grid(True)

    # --- Plot azimuthal angle distribution ---
    plt.figure(figsize=(6,4))
    plt.hist(phi_array, bins=50, range=(np.min(phi_array), np.max(phi_array)),
             histtype='step', color='green', density=True)
    plt.xlabel("φ [rad]")
    plt.ylabel("Number of particles")
    plt.title(f"Azimuthal angle distribution ({collection_name})")
    plt.grid(True)

    plt.show()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} input.slcio [collection_name]")
        sys.exit(1)

    fname = sys.argv[1]
    colname = sys.argv[2] if len(sys.argv) > 2 else "MCParticle"

    plot_truth_angles(fname, colname)
