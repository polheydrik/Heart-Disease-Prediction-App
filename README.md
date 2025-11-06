# Heart Disease Prediction App

This repository contains a desktop application built with Python and PyQt6 that uses a Gaussian Naive Bayes classifier to predict the presence and severity of heart disease based on patient physiological data.
The application trains the model upon startup using the provided data file and offers a user-friendly graphical interface for real-time predictions.
---
## Features
* **Custom Naive Bayes Implementation:** The core classification logic (mean, standard deviation calculation, and prediction probability) is implemented from scratch using fundamental Python libraries (`math`, `csv`).
* **Desktop GUI:** Built with the PyQt6 framework for a clean, blue-themed, and responsive interface.
* **Data Handling:** Automatically converts the raw comma-separated data from `heartdisease.txt` into a structured `heartdisease.csv` file upon execution.
* **Prediction Output:** Displays the predicted diagnosis (No heart disease or severity level 1-4), the overall confidence score, and the probability breakdown for all possible severity classes.
---
## Prerequisites
Before running the application, ensure you have Python 3.x installed and the following libraries:
```bash
pip install numpy PyQt6
````

### Data File Requirement

## This application requires a raw data file named **`heartdisease.txt`** in the root directory. This file should contain comma-separated patient data. The expected format and features are based on the popular **Cleveland Heart Disease dataset**.

## ⚙️ How to Run

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/polheydrik/Heart-Disease-Prediction-App
    cd Heart-Disease-Prediction-App
    ```
2.  **Place the data file:**
    Ensure your **`heartdisease.txt`** file is in the same directory as `naive bayes.py`.
3.  **Execute the script:**
    ```bash
    python "Heart_Disease_Predictor.py"
    ```

## The application window should appear, ready for input.

## 💻 Usage

The GUI provides **13 input fields** corresponding to the patient's characteristics.
The GUI provides **13 input fields** corresponding to the patient's characteristics.
| Field Name | Description | Example Input |
| :--- | :--- | :--- |
| **Age** | Patient's age in years. | 63 |
| **Sex (1 = Male; 0 = Female)** | 1 for Male, 0 for Female. | 1 |
| **Chest Pain Type (1-4)** | Type of chest pain (1-4). | 3 |
| **resting blood pressure(in mm Hg on admission to the hospital)** | Resting blood pressure (in mm Hg). | 145 |
| **Serum Cholesterol in mg/dl** | Serum Cholesterol in mg/dl. | 233 |
| **fasting blood sugar \> 120 mg/dl (1 = true; 0 = false)** | Fasting blood sugar \> 120 mg/dl (1 = true; 0 = false). | 1 |
| **Resting Electrocardiographic Results** | Resting Electrocardiographic Results (0-2). | 2 |
| **maximum heart rate achieved** | Maximum heart rate achieved. | 150 |
| **exercise induced angina (1 = yes; 0 = no)** | Exercise induced angina (1 = yes; 0 = no). | 0 |
| **ST depression induced by exercise relative to rest** | ST depression induced by exercise relative to rest. | 2.3 |
| **slope of the peak exercise ST segment** | Slope of the peak exercise ST segment (1-3). | 3 |
| **number of major vessels (0-3) colored by flourosopy** | Number of major vessels (0-3) colored by fluoroscopy. | 0 |
| **thal: 3 = normal; 6 = fixed defect; 7 = reversable defect** | Thalassemia: 3 = normal; 6 = fixed defect; 7 = reversible defect. | 6 |

1.  Enter valid numeric values into all 13 fields.
2.  Click the **`Predict`** button.
3.  The results will appear below, indicating the predicted diagnosis (**Severity level 0-4**) and the model's confidence in that prediction.

-----

## 🛠️ Model Details

The application uses a **Gaussian Naive Bayes** model. The prediction logic relies on the assumption that features are normally distributed and conditionally independent given the class.
The training process calculates the **mean** ($\mu$) and **standard deviation** ($\sigma$) for each of the 13 features within each diagnosis class (**0, 1, 2, 3, 4**).
The probability for a new instance is calculated using the **Gaussian Probability Density Function**:
$$ P(x \mid C) = \frac{1}{\sqrt{2\pi\sigma^2}} e^{-\frac{(x - \mu)^2}{2\sigma^2}} $$
The final prediction is the class with the **highest probability product**.