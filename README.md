# FrekuensiWavelet
# 📊 Analisis dan Filtering Domain Frekuensi dengan FFT dan Wavelet

Proyek ini merupakan implementasi pengolahan citra digital menggunakan pendekatan domain frekuensi dan transformasi wavelet.<br>
Fokus utama dari proyek ini adalah menganalisis distribusi frekuensi pada citra serta menerapkan berbagai teknik filtering untuk meningkatkan kualitas citra.<br><br>

---

## 🎯 Tujuan

* Menganalisis citra menggunakan Transformasi Fourier (FFT)<br>
* Memahami peran magnitude dan phase dalam citra<br>
* Menerapkan filtering domain frekuensi (lowpass, gaussian, notch)<br>
* Mengimplementasikan transformasi wavelet (Haar & db4)<br>
* Membandingkan performa metode FFT dan Wavelet<br><br>

---

## 🖼️ Dataset

Proyek ini menggunakan dua jenis citra:<br>

* **Citra natural** → memiliki tekstur dan tepi kompleks<br>
* **Citra noise periodik** → citra dengan gangguan pola sinusoidal (garis-garis)<br><br>

Noise periodik dibuat secara sintetik menggunakan fungsi sinus untuk mensimulasikan gangguan frekuensi tertentu.<br><br>

---

## ⚙️ Teknologi yang Digunakan

* Python<br>
* NumPy<br>
* OpenCV<br>
* Matplotlib<br>
* PyWavelets<br>
* Scikit-image<br><br>

---

## 🔬 Fitur Utama

### 1. Transformasi Fourier (FFT)

* Menghitung FFT dari citra<br>
* Visualisasi magnitude spectrum dan phase spectrum<br>
* Rekonstruksi citra dari:<br>

  * Phase saja<br>
  * Magnitude saja<br><br>

📌 Insight:<br>
Phase menyimpan informasi struktur citra, sedangkan magnitude merepresentasikan distribusi energi frekuensi.<br><br>

---

### 2. Filtering Domain Frekuensi

* Ideal Lowpass Filter<br>
* Gaussian Lowpass Filter<br>
* Notch Filter (untuk noise periodik)<br><br>

📌 Insight:<br>

* Lowpass → menghaluskan citra<br>
* Notch → efektif menghilangkan pola noise berulang<br><br>

---

### 3. Transformasi Wavelet

* Dekomposisi hingga level 2<br>
* Menggunakan wavelet Haar dan Daubechies (db4)<br>
* Rekonstruksi citra dari koefisien wavelet<br><br>

📌 Insight:<br>
Wavelet mampu merepresentasikan citra dalam multi-resolusi dan mempertahankan detail lokal.<br><br>

---

## 📈 Hasil dan Analisis

### 🔹 FFT Analysis

* Frekuensi rendah terpusat di tengah spektrum<br>
* Phase lebih penting dalam mempertahankan bentuk citra<br><br>

### 🔹 Filtering

* Notch filter berhasil mengurangi noise periodik<br>
* Ideal filter menyebabkan efek ringing<br><br>

### 🔹 Wavelet

* Rekonstruksi hampir identik dengan citra asli<br>
* Lebih baik dalam mempertahankan detail dibanding FFT<br><br>

---

## 📊 Evaluasi

* **PSNR**: 24.79 dB<br>
* **Waktu komputasi**: 0.27 detik<br><br>

📌 Interpretasi:<br>
Hasil menunjukkan bahwa filtering berhasil mengurangi noise, namun masih terdapat penurunan kualitas citra akibat hilangnya detail.<br><br>

---

## 📁 Struktur Proyek

```
├── FrekuensiWavelet.py
├── natural.jpg
├── noise.jpg
├── README.md
```

---

## 🚀 Cara Menjalankan

1. Install dependencies:

```
pip install numpy opencv-python matplotlib PyWavelets scikit-image
```

2. Jalankan program:

```
python FrekuensiWavelet.py
```

---

## 🧠 Kesimpulan

Transformasi Fourier efektif untuk analisis frekuensi global dan penghilangan noise periodik.<br>
Sementara itu, transformasi wavelet lebih unggul dalam mempertahankan detail citra karena kemampuannya dalam analisis multi-resolusi.<br><br>

Kombinasi kedua metode ini memberikan pendekatan yang kuat dalam pengolahan citra digital.<br><br>

---
