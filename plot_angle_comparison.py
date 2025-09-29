#!/usr/bin/env python3
import sys
import numpy as np
import matplotlib.pyplot as plt
from pyLCIO import IOIMPL

def get_angles(filename, collection_name="MCParticle", max_particles=1.0e6):
    reader = IOIMPL.LCFactory.getInstance().createLCReader()
    reader.open(filename)

    theta_list = []
    phi_list = []

    for event in reader:
        if collection_name not in event.getCollectionNames():
            continue

        col = event.getCollection(collection_name)
        for particle in col:
            momentum = particle.getMomentum()
            px, py, pz = momentum[0], momentum[1], momentum[2]
            p = np.sqrt(px**2 + py**2 + pz**2)
            if p == 0:
                continue

            theta_list.append(np.arccos(pz / p))
            phi_list.append(np.arctan2(py, px))

            if len(theta_list) >= max_particles:
                break
        if len(theta_list) >= max_particles:
            break

    reader.close()
    return np.array(theta_list), np.array(phi_list)


def plot_comparison(file1, file2, collection_name="MCParticle"):
    theta1, phi1 = get_angles(file1, collection_name)
    theta2, phi2 = get_angles(file2, collection_name)

    label1=file1
    label2=file2

    if 'BIB' in file1 or 'bib' in file1:
        label1 = "Beam-Induced-Background"
        label2 = "Signal"
    elif 'BIB' in file2 or 'bib' in file2:
        label1 = "Signal"
        label2 = "Beam-Induced-Background"

    # --- Polar angle comparison ---
    plt.figure(figsize=(6,4))
    plt.hist(theta1, bins=50, range=(0, np.pi),
             histtype='step', color='blue', lw=2,
             density=True, label=label1)
    plt.hist(theta2, bins=50, range=(0, np.pi),
             histtype='step', color='red', lw=2,
             density=True, label=label2)
    xticks = [0, 0.25*np.pi, 0.5*np.pi, 0.75*np.pi, 1.0*np.pi]
    xtick_labels = ['0', r'$\pi/4$', r'$\pi/2$', r'$3\pi/4$', r'$\pi$']
    plt.xticks(xticks, xtick_labels)
    plt.xlabel("θ [rad]")
    plt.ylabel("Normalized counts")
    plt.title(f"Polar angle comparison ({collection_name})")
    plt.legend()
    plt.grid(True)
    plt.savefig('angle_comp_polar.png')

    # --- Azimuthal angle comparison ---
    plt.figure(figsize=(6,4))
    plt.hist(phi1, bins=50, range=(-np.pi, np.pi),
             histtype='step', color='blue', lw=2,
             density=True, label=label1)
    plt.hist(phi2, bins=50, range=(-np.pi, np.pi),
             histtype='step', color='red', lw=2,
             density=True, label=label2)
    xticks = [-np.pi, -0.5*np.pi, 0, 0.5*np.pi, np.pi]
    xtick_labels = [r'$-\pi$', r'$-\pi/2$', '0', r'$\pi/2$', r'$\pi$']
    plt.xticks(xticks, xtick_labels)
    plt.xlabel("φ [rad]")
    plt.ylabel("Normalized counts")
    plt.title(f"Azimuthal angle comparison ({collection_name})")
    plt.legend()
    plt.grid(True)
    plt.savefig('angle_comp_azimuth.png')

    plt.show()


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(f"Usage: {sys.argv[0]} file1.slcio file2.slcio [collection_name]")
        sys.exit(1)

    file1 = sys.argv[1]
    file2 = sys.argv[2]
    colname = sys.argv[3] if len(sys.argv) > 3 else "MCParticle"

    plot_comparison(file1, file2, colname)
