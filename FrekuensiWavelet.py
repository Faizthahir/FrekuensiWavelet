import cv2
import numpy as np
import matplotlib.pyplot as plt
import pywt
import time
from skimage.metrics import peak_signal_noise_ratio as psnr

def load_image(path, gray=True):
    img = cv2.imread(path)
    if gray:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return img

def fft_analysis(image):
    f = np.fft.fft2(image)
    fshift = np.fft.fftshift(f)

    magnitude = 20 * np.log(np.abs(fshift) + 1)
    phase = np.angle(fshift)

    return fshift, magnitude, phase

def reconstruct_from_magnitude_phase(magnitude, phase):
    complex_spectrum = np.exp(magnitude / 20) * np.exp(1j * phase)
    f_ishift = np.fft.ifftshift(complex_spectrum)
    img_back = np.fft.ifft2(f_ishift)
    return np.abs(img_back)

def reconstruct_only_phase(phase):
    complex_spectrum = np.exp(1j * phase)
    img_back = np.fft.ifft2(np.fft.ifftshift(complex_spectrum))
    return np.abs(img_back)

def reconstruct_only_magnitude(magnitude):
    complex_spectrum = np.exp(magnitude / 20)
    img_back = np.fft.ifft2(np.fft.ifftshift(complex_spectrum))
    return np.abs(img_back)

def ideal_lowpass(shape, cutoff):
    rows, cols = shape
    crow, ccol = rows // 2, cols // 2
    mask = np.zeros((rows, cols), np.uint8)

    for i in range(rows):
        for j in range(cols):
            if np.sqrt((i - crow)**2 + (j - ccol)**2) <= cutoff:
                mask[i, j] = 1
    return mask

def gaussian_lowpass(shape, cutoff):
    rows, cols = shape
    crow, ccol = rows // 2, cols // 2

    x = np.arange(rows)
    y = np.arange(cols)
    X, Y = np.meshgrid(x, y)

    D = np.sqrt((X - crow)**2 + (Y - ccol)**2)
    mask = np.exp(-(D**2) / (2 * (cutoff**2)))
    return mask

def apply_filter(fshift, mask):
    return fshift * mask

def reconstruct_image(fshift):
    f_ishift = np.fft.ifftshift(fshift)
    img_back = np.fft.ifft2(f_ishift)
    return np.abs(img_back)

def notch_filter(shape, centers, radius=10):
    rows, cols = shape
    mask = np.ones((rows, cols), np.uint8)

    for center in centers:
        cx, cy = center
        for i in range(rows):
            for j in range(cols):
                if np.sqrt((i - cx)**2 + (j - cy)**2) <= radius:
                    mask[i, j] = 0
    return mask

def wavelet_decomposition(image, wavelet='haar', level=2):
    coeffs = pywt.wavedec2(image, wavelet=wavelet, level=level)
    return coeffs

def wavelet_reconstruction(coeffs, wavelet='haar'):
    return pywt.waverec2(coeffs, wavelet)

def show_images(titles, images):
    plt.figure(figsize=(12, 8))
    for i in range(len(images)):
        plt.subplot(2, 3, i+1)
        plt.imshow(images[i], cmap='gray')
        plt.title(titles[i])
        plt.axis('off')
    plt.show()

if __name__ == "__main__":
    
    # Load images
    img1 = load_image("natural.jpg")
    img2 = load_image("noise.jpg")

    fshift, magnitude, phase = fft_analysis(img1)

    recon_phase = reconstruct_only_phase(phase)
    recon_mag = reconstruct_only_magnitude(magnitude)

    show_images(
        ["Original", "Magnitude", "Phase", "Only Phase", "Only Magnitude"],
        [img1, magnitude, phase, recon_phase, recon_mag]
    )

    start = time.time()

    mask = ideal_lowpass(img1.shape, cutoff=50)
    filtered = apply_filter(fshift, mask)
    img_filtered = reconstruct_image(filtered)

    end = time.time()

    print("PSNR:", psnr(img1, img_filtered))
    print("Time:", end - start)

    fshift_noise, _, _ = fft_analysis(img2)

    centers = [(100, 100), (150, 150)]
    notch = notch_filter(img2.shape, centers)

    filtered_noise = apply_filter(fshift_noise, notch)
    clean_img = reconstruct_image(filtered_noise)

    show_images(
        ["Noisy", "Cleaned"],
        [img2, clean_img]
    )

    coeffs = wavelet_decomposition(img1, wavelet='db4', level=2)

    reconstructed = wavelet_reconstruction(coeffs, wavelet='db4')

    show_images(
        ["Original", "Reconstructed (Wavelet)"],
        [img1, reconstructed]
    )