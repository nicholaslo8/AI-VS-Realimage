This repository contains the code and resources for a machine learning project that aims to classify images as either real or AI-generated using Convolutional Neural Networks (CNNs)

The Real vs AI Generated Image Classifier project utilizes CNNs to accurately distinguish between real and AI-generated images. The model was built using TensorFlow's Keras API.

## Model Performance

The trained image classification model achieved the following performance metrics:

- **Precision**: 0.928085
- **Recall**: 0.896496
- **Accuracy**: 0.913238

These metrics indicate that the model exhibits high precision and recall, with an overall accuracy of 91.32% in classifying real and AI-generated images.

## Dataset

The dataset used for training and evaluation consists of two categories of images:

- **REAL images**: These images are sourced from the Krizhevsky & Hinton's CIFAR-10 dataset, which is a widely-used benchmark dataset for image classification tasks.
- **FAKE images**: These images were generated using the equivalent of CIFAR-10 with Stable Diffusion version 1.4.

The combined dataset provides a diverse set of real and AI-generated images for training the classification model.

### References
Krizhevsky, A., & Hinton, G. (2009). Learning multiple layers of features from tiny images.

Bird, J.J., Lotfi, A. (2023). CIFAKE: Image Classification and Explainable Identification of AI-Generated Synthetic Images. arXiv preprint arXiv:2303.14126.

Real images are from Krizhevsky & Hinton (2009), fake images are from Bird & Lotfi (2023).

==========================================================================================================================================================================================
## Installation

Untuk mengatur dan menjalankan proyek ini secara lokal, ikuti langkah-langkah berikut:

1.  **Clone repositori (jika berlaku):**
    Jika Anda mendapatkan proyek melalui Git, clone repositori:
    ```bash
    git clone <repository_url> # Ganti dengan URL repositori Anda yang sebenarnya
    cd ai-v-real-master # Atau nama direktori proyek Anda
    ```
    Jika tidak, navigasikan ke direktori proyek Anda.

2.  **Buat virtual environment (disarankan):**
    ```bash
    python -m venv venv
    # Di macOS/Linux:
    source venv/bin/activate
    # Di Windows:
    venv\Scripts\activate
    ```

3.  **Instal dependensi:**
    Pertama, buat file `requirements.txt` di direktori root proyek Anda dengan konten berikut (lihat bagian di bawah untuk detail file `requirements.txt`):
    ```
    Flask
    tensorflow
    numpy
    ```
    Kemudian, instal dependensi menggunakan pip:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Untuk menggunakan AI vs Real Image Classifier, ikuti langkah-langkah berikut:

1.  **Jalankan aplikasi Flask:**
    ```bash
    python app.py
    ```

2.  **Buka browser web Anda:**
    Navigasikan ke `http://127.0.0.1:5000/` (atau alamat yang ditampilkan di terminal Anda).

3.  **Unggah gambar:**
    Pilih file gambar (misalnya, JPG, PNG) dan klik "Upload and Analyze" untuk mendapatkan prediksi apakah gambar tersebut asli atau dibuat oleh AI.


## Example
<img width="761" height="412" alt="image" src="https://github.com/user-attachments/assets/06d7fecd-9165-4324-af00-6de92311859b" />


    
