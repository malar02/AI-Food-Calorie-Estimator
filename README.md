# 🍎 AI Food Calorie Estimator using Deep Learning

An AI-powered web application that recognizes food items from images and estimates their nutritional values using Deep Learning. The application is built using TensorFlow, MobileNetV2, and Streamlit, enabling users to identify food items and monitor their dietary intake.

---

## 📌 Features

- 🍎 Food Image Recognition
- 🤖 Deep Learning using MobileNetV2
- 📷 Upload Food Images
- 🔥 Calorie Estimation
- 🥩 Protein Information
- 🍞 Carbohydrates Information
- 🧈 Fat Information
- 📊 Prediction Confidence
- ⚖️ BMI Calculator
- 📈 Daily Calorie Tracker
- 🌐 Interactive Streamlit Web Application

---

## 🛠 Technologies Used

- Python
- TensorFlow
- Keras
- MobileNetV2
- Streamlit
- NumPy
- OpenCV
- Pillow
- Matplotlib
- Pandas

---

## 📂 Project Structure

```
Food-Calorie-Estimator/
│
├── dataset/
│   ├── train/
│   └── test/
│
├── model/
│   └── food_model.h5
│
├── app.py
├── train.py
├── predict.py
├── requirements.txt
├── README.md
└── class_names.json
```

---

## 📥 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Food-Calorie-Estimator.git
```

Move into the project folder

```bash
cd Food-Calorie-Estimator
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Train the Model

```bash
python train.py
```

---

## 🔍 Predict a Food Image

```bash
python predict.py
```

---

## 🌐 Run the Web Application

```bash
streamlit run app.py
```

Open your browser and visit:

```
http://localhost:8501
```

---

## 🧠 Model Information

- Model: MobileNetV2 (Transfer Learning)
- Framework: TensorFlow/Keras
- Image Size: 224 × 224
- Number of Classes: 36
- Optimizer: Adam
- Loss Function: Categorical Crossentropy

---

## 📊 Sample Output

```
Prediction

Food : Apple
Confidence : 99.51%

Calories : 52 kcal / 100g
Protein : 0.3 g
Carbohydrates : 14 g
Fat : 0.2 g
```

---

## 🚀 Future Enhancements

- 🎥 Real-time Webcam Food Detection
- 📊 Nutrition Dashboard
- 💾 SQLite Database for Prediction History
- 📄 Download PDF Nutrition Report
- ☁️ Deploy on Streamlit Cloud
- 👤 User Login System
- 📱 Mobile Responsive Design

---

## 📸 Screenshots

Add screenshots of your Streamlit application here.

---

## 👩‍💻 Author

**Tamilmalar R**

Computer Science and Engineering Student

---

## 📜 License

This project is intended for educational and research purposes.

---

⭐ If you found this project useful, consider giving it a star on GitHub!