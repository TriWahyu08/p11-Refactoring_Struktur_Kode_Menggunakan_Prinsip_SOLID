# **Analisis dan Refactoring Kelas Validasi Registrasi Mahasiswa**
#### menganalisis kelas ValidatorManager asli (asumsi: kelas ini melakukan validasi SKS dan Prasyarat dalam satu metode) dan menjelaskan pelanggaran prinsip SOLID.

#### Kelas ValidatorManager awal melanggar tiga prinsip utama dari SOLID:

### **1. Pelanggaran Single Responsibility Principle (SRP)**
#### **> Identifikasi**: Kelas ValidatorManager memiliki lebih dari satu alasan untuk berubah. Ia bertanggung jawab untuk:
#### - Validasi batas SKS (SksLimitRule).
#### - Validasi prasyarat mata kuliah (PrerequisiteRule).
#### **> Dampak**: Jika aturan validasi SKS berubah, atau jika aturan prasyarat berubah, kelas ini harus diubah. Ini melanggar SRP, yang menyatakan bahwa sebuah kelas harus hanya memiliki satu alasan untuk diubah.

### **2. Pelanggaran Open/Closed Principle (OCP)**
#### **> Identifikasi**: Setiap kali ada aturan validasi baru (misalnya, menambahkan validasi Bentrok Jadwal, atau validasi status pembayaran), method validasi di dalam ValidatorManager harus dimodifikasi dengan menambahkan cabang if/else baru.
#### **> Dampak**: Kelas tidak tertutup untuk modifikasi (harus diubah saat ada aturan baru) dan tidak terbuka untuk ekstensi (aturan baru tidak bisa ditambahkan tanpa menyentuh kode inti).

### **3. Pelanggaran Dependency Inversion Principle (DIP)**
#### **> Identifikasi**: Kelas ValidatorManager bergantung (dependensi) langsung pada implementasi validasi tingkat rendah (misalnya, logika hardcoded untuk SKS dan Prasyarat).

#### **> Dampak**: Kelas tingkat tinggi (ValidatorManager) bergantung pada detail tingkat rendah, bukan pada abstraksi (antarmuka). Ini membuat sistem kaku dan sulit diganti implementasi validasinya.