# 🤖 AI Rock Paper Scissors (Streamlit + ML)

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)
![ML](https://img.shields.io/badge/Model-Decision%20Tree-green)

---

## 📌 Overview

An interactive **AI-powered Rock, Paper, Scissors game** built with **Streamlit** and **Machine Learning**.

Unlike traditional implementations, this app uses a **Decision Tree Classifier** to **learn user behavior** and predict the next move — making the computer opponent smarter over time.

---

## 🎯 Features

* 🎮 Interactive Streamlit UI
* 🧠 AI that learns user patterns
* 📊 Real-time scoreboard
* 📜 Game history tracking
* 🔄 Reset game functionality
* ⚡ Fast and lightweight

---

## 🧠 How the AI Works

The model learns sequential patterns in your moves:

* **Input (X):** Previous move
* **Output (y):** Next move

After training:

* The AI predicts your next move
* Plays the **counter move** to win

---

### Example:

```
User Pattern: Rock → Paper → Rock → Paper  
AI Learns: After Rock → likely Paper  
AI Plays: Scissors (to beat Paper)
```

---

## 🛠️ Tech Stack

| Category  | Technology               |
| --------- | ------------------------ |
| Language  | Python                   |
| Frontend  | Streamlit                |
| ML Model  | Decision Tree Classifier |
| Libraries | NumPy, Scikit-learn      |

---

## 📂 Project Structure

```
.
├── app.py              # Main Streamlit application
├── README.md           # Documentation
├── reqiurements.txt    # Preject Dependencies
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Hansder01/AI-Based-Rock-Paper-Scissors
cd AI-Based-Rock-Paper-Scissors
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

*(or manually)*

```bash
pip install streamlit numpy scikit-learn
```

### 3️⃣ Run the App

```bash
streamlit run app.py
```

---

## 🎮 Game Logic

### Move Encoding

| Move     | Encoded Value |
| -------- | ------------- |
| Rock     | 0             |
| Paper    | 1             |
| Scissors | 2             |

### Rules

* 🪨 Rock beats Scissors
* 📄 Paper beats Rock
* ✂️ Scissors beats Paper

---

## 📊 Model Details

* Model: `DecisionTreeClassifier`
* Minimum training data: **3 moves**
* Training approach:

  ```
  Previous Move → Next Move Prediction
  ```

---

## 🔄 Reset Functionality

Resets:

* Scores
* User move history
* Model training data
* Game history

---

## 🧑‍💻 Author

**Sayan Bhanja Chowdhury**
📊 Aspiring Data Scientist | 💻 Developer

---

## ⭐ Support

If you like this project:

* ⭐ Star the repository
* 🍴 Fork it
* 🧠 Contribute improvements

---
