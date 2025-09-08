# 👤 Gender Classification Web App

A Flask-based web application that performs **real-time gender classification** on uploaded images.  
The system integrates **OpenCV Haar Cascades** for face detection, **PCA (Eigenfaces)** for dimensionality reduction, and a trained **SVM model** for classification.

---

## 📂 Project Structure

```

.
├─ main.py                         # Flask entry point & routes
├─ views.py                        # View functions & upload handling
├─ face\_recognition.py             # Face detection & classification pipeline
├─ model/
│  ├─ haarcascade\_frontalface\_default.xml   # Haar Cascade face detector
│  ├─ face\_recognition\_model.pkl            # Trained SVM classifier
│  └─ pca\_dict.pkl                          # PCA model & mean face
├─ static/
│  ├─ upload/                     # Uploaded images
│  └─ predict/                     # Prediction results (annotated faces, ROIs, eigenfaces)
├─ templates/
│  ├─ index.html                   # Home page
│  ├─ app.html                     # App landing page
│  └─ gender.html                  # Upload form + prediction results

````

---

## ⚙️ Setup

### 1. Create environment & install dependencies
```bash
# Python 3.9–3.11 recommended
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install flask opencv-python scikit-learn matplotlib numpy
````

### 2. Place models

Ensure the following files exist in `model/`:

* `haarcascade_frontalface_default.xml`
* `face_recognition_model.pkl`
* `pca_dict.pkl`

---

## 🚀 Run the App

```bash
python main.py
```

Access in your browser:

```
http://127.0.0.1:5000/
```

---

## 🧠 How It Works

1. **Face Detection**
   Uses OpenCV Haar Cascade to locate faces in grayscale images.

2. **Preprocessing**

   * Convert to grayscale
   * Normalize pixel values to `[0,1]`
   * Resize to `100×100`
   * Flatten to `1×10000`
   * Subtract mean face from PCA dictionary

3. **Feature Extraction**
   Apply **PCA transform** to reduce dimensionality into eigenfaces.

4. **Classification**
   The reduced features are fed into a trained **SVM classifier** that predicts gender (`male` or `female`) with a probability score.

5. **Visualization**

---
---
## 📬 Acknowledgments
* Flask for serving the web interface

```


* OpenCV for Haar Cascade face detection
* scikit-learn for PCA + SVM

---

* `/` → Home page
* `/app/` → Application landing page
* `/app/gender` → Upload image & get gender classification

## 🔌 Routes


## 🖼️ Example Output


* Input: User uploads a portrait photo via `/app/gender` route
* Output: Annotated image with bounding boxes & gender labels, plus grayscale/eigenface visualizations

   * Bounding boxes drawn around detected faces
   * Cropped ROI & eigenfaces saved in `static/predict/`

