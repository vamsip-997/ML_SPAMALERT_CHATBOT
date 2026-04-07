<<<<<<< HEAD
# **ML SpamAlert Project** 🚀

**A modern, responsive Machine Learning dashboard for real-time spam detection.**

---

## **Overview**
This project provides a **FastAPI-powered** web application that uses a **Naive Bayes** machine learning model to classify text messages as either **Spam** or **Not Spam**. It features a polished dashboard with a real-time confidence meter and a dark mode toggle.

---

## **Core Features** 🌟
*   **Real-time Analysis**: Get instant predictions with confidence scoring.
*   **Clean Dashboard**: A beautiful, responsive UI with interactive sample cards.
*   **Dark Mode**: Seamless theme switching with persistent user preference.
*   **Fast API**: High-performance backend using FastAPI and Scikit-Learn.
*   **Confidence Meter**: Visual feedback on the model's certainty for every prediction.
*   **Message Stats**: Automatic character and word counting for input text.

---

## **Tech Stack** 🛠️
*   **Backend**: Python, FastAPI, Uvicorn
*   **Machine Learning**: Scikit-Learn (Multinomial Naive Bayes)
*   **Frontend**: Vanilla HTML5, CSS3 (Custom Variables), JavaScript (ES6)

---

## **Installation & Setup** ⚙️

### **1. Install Dependencies**
Ensure you have Python installed, then run:
```powershell
python -m pip install -r requirements.txt
```

### **2. Launch the Application**
Start the development server using the module form of Uvicorn:
```powershell
python -m uvicorn app:app --reload
```

### **3. Access the Dashboard**
Open your browser and navigate to:
**[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

---

## **API Usage** 🔌
The API can be accessed programmatically via the `/predict` endpoint:

**Endpoint:** `GET /predict?msg=your_message_here`

**Example Response:**
```json
{
    "message": "free money now",
    "prediction": "spam",
    "confidence": 88.5
}
```

---

## **Running Tests** 🧪
The project includes a comprehensive test suite to ensure API integrity:
```powershell
python test_app.py
```

---

## **Project Structure** 📂
*   **`app.py`**: Main application logic, ML model training, and HTML dashboard.
*   **`test_app.py`**: Unit tests for API endpoints and dashboard delivery.
*   **`requirements.txt`**: List of required Python packages.

---

**Developed with ❤️ using Gemini CLI**
=======
# ML_SPAMALERT_CHATBOT
>>>>>>> d19a614d3e1f650776873c85d6c319e7c716ad93
