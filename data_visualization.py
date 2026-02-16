import h5py
import numpy as np
import matplotlib.pyplot as plt

# Path to your NISAR HDF5 file
file_path = r"C:\Users\anant\Downloads\NISAR_L2_PR_GSLC_004_076_A_022_2005_QPDH_A_20251103T110514_20251103T110549_X05007_N_F_J_001.h5"

with h5py.File(file_path, "r") as f:
    # Paths to polarizations
    paths = {
        "HH": "science/LSAR/GSLC/grids/frequencyA/HH",
        "HV": "science/LSAR/GSLC/grids/frequencyA/HV",
        "VH": "science/LSAR/GSLC/grids/frequencyA/VH",
        "VV": "science/LSAR/GSLC/grids/frequencyA/VV"
    }
    
    # Load the complex data for each polarization
    data_complex = {}
    for pol, path in paths.items():
        data_complex[pol] = f[path][:]

# Compute amplitude and phase for each polarization
amplitude = {pol: np.abs(data_complex[pol]) for pol in data_complex}
phase = {pol: np.angle(data_complex[pol]) for pol in data_complex}
amplitude = np.abs(data_complex)
phase = np.angle(data_complex)

# Plot amplitude
plt.figure(figsize=(10,5))
plt.imshow(amplitude, cmap='gray')
plt.title('Amplitude')
plt.colorbar()
plt.show()

# Plot phase
plt.figure(figsize=(10,5))
plt.imshow(phase, cmap='twilight')
plt.title('Phase')
plt.colorbar()
plt.show()