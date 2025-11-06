import sys
import csv
import numpy as np
import math
import random
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, \
    QPushButton, QGridLayout, QScrollArea, QFrame
from PyQt6.QtGui import QFont, QPalette, QColor, QPixmap
from PyQt6.QtCore import Qt


# convert txt file to csv
with open('heartdisease.txt', 'r') as in_file:
    stripped = (line.strip() for line in in_file)
    lines = (line.split(",") for line in stripped if line)
    with open('heartdisease.csv', 'w', newline='') as out_file:
        writer = csv.writer(out_file)
        writer.writerow(('age', 'sex', 'cp', 'restbp', 'chol', 'fbs', 'restecg',
                         'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal', 'num'))
        writer.writerows(lines)

# calculating mean of column values belonging to one class
def mean(columnvalues):
    return sum(float(x) for x in columnvalues) / len(columnvalues)

# calculating standard deviation of column values belonging to one class
def stdev(columnvalues):
    avg = mean(columnvalues)
    variance = sum(pow(float(x) - avg, 2) for x in columnvalues) / (len(columnvalues) - 1)
    return math.sqrt(variance)

# Reading CSV file
filename = 'heartdisease.csv'
with open(filename, "r") as file:
    lines = csv.reader(file)
    dataset = [list(map(float, row)) for row in list(lines)[1:]]

# Separate list according to class
classlist = {}
for row in dataset:
    class_num = row[-1]
    if class_num not in classlist:
        classlist[class_num] = []
    classlist[class_num].append(row)

# Preparing data class wise
class_data = {}
for class_num, rows in classlist.items():
    class_data[class_num] = [
        (mean(column), stdev(column))
        for column in zip(*rows)
    ][:13]  # Exclude the last column (class)

def predict_single_instance(instance, class_data):
    class_probability = {}
    for class_num, row in class_data.items():
        class_probability[class_num] = 1
        for j, (calculated_mean, calculated_dev) in enumerate(row):
            x = float(instance[j])
            if calculated_dev != 0:
                exponent = -(math.pow(x - calculated_mean, 2) / (2 * math.pow(calculated_dev, 2)))
                probability = (1 / (math.sqrt(2 * math.pi) * calculated_dev)) * math.exp(exponent)
                class_probability[class_num] *= probability

    total_probability = sum(class_probability.values())
    normalized_probabilities = {class_num: prob / total_probability for class_num, prob in class_probability.items()}

    resultant_class = max(normalized_probabilities, key=normalized_probabilities.get)
    return resultant_class, normalized_probabilities


class HeartDiseaseApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Heart Disease Predictor")
        self.setGeometry(100, 100, 800, 600)

        # Set background color and font color
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor(0, 100, 200))  # Blue background
        palette.setColor(QPalette.ColorRole.WindowText, Qt.GlobalColor.white)  # White text
        self.setPalette(palette)

        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout(main_widget)

        logo_container = QFrame()
        logo_container.setStyleSheet("background-color: white;")
        logo_container.setFixedHeight(120)  # Adjust this value as needed
        logo_layout = QVBoxLayout(logo_container)

        # Title
        logo_label = QLabel()
        logo_pixmap = QPixmap("heart.png")  # Make sure 'heart.png' is in the same directory as your script
        logo_label.setPixmap(logo_pixmap.scaled(300, 100, Qt.AspectRatioMode.KeepAspectRatio))
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(logo_label)

        # Input fields
        input_widget = QWidget()
        input_layout = QGridLayout(input_widget)
        self.entries = []
        labels = ['Age', 'Sex (1 = Male; 0 = Female)', 'Chest Pain Type (1-4)',
                  'resting blood pressure(in mm Hg on admission to the hospital)', 'Serum Cholesterol in mg/dl', 'fasting blood sugar > 120 mg/dl (1 = true; 0 = false)', 'Resting Electrocardiographic Results', 'maximum heart rate achieved', 'exercise induced angina (1 = yes; 0 = no)', 'ST depression induced by exercise relative to rest', 'slope of the peak exercise ST segment', 'number of major vessels (0-3) colored by flourosopy',
                  'thal: 3 = normal; 6 = fixed defect; 7 = reversable defect']

        for i, label in enumerate(labels):
            label_widget = QLabel(label)
            label_widget.setFont(QFont("Arial", 12))
            input_layout.addWidget(label_widget, i // 2, (i % 2) * 2)

            entry = QLineEdit()
            entry.setFont(QFont("Arial", 12))
            entry.setStyleSheet("background-color: white; color: black;")
            input_layout.addWidget(entry, i // 2, (i % 2) * 2 + 1)
            self.entries.append(entry)

        main_layout.addWidget(input_widget)

        # Predict button
        predict_button = QPushButton("Predict")
        predict_button.setFont(QFont("Arial", 14))
        predict_button.setStyleSheet("background-color: #4CAF50; color: white; padding: 10px;")
        predict_button.clicked.connect(self.predict)
        main_layout.addWidget(predict_button)

        # Result area
        self.result_widget = QWidget()
        self.result_layout = QVBoxLayout(self.result_widget)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setWidget(self.result_widget)
        main_layout.addWidget(scroll_area)

    def predict(self):
        try:
            new_patient = [float(entry.text()) for entry in self.entries]
            predicted_num, probabilities = predict_single_instance(new_patient, class_data)

            # Clear previous results
            for i in reversed(range(self.result_layout.count())):
                self.result_layout.itemAt(i).widget().setParent(None)

            # Display results
            result_text = f"Predicted diagnosis: {'No heart disease' if predicted_num == 0 else f'Heart disease (severity level {predicted_num})'}"
            result_label = QLabel(result_text)
            result_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
            self.result_layout.addWidget(result_label)

            confidence_text = f"Confidence: {probabilities[predicted_num]:.2%}"
            confidence_label = QLabel(confidence_text)
            confidence_label.setFont(QFont("Arial", 14))
            self.result_layout.addWidget(confidence_label)

            # Display probabilities for all classes
            prob_title = QLabel("Probabilities for all levels:")
            prob_title.setFont(QFont("Arial", 14, QFont.Weight.Bold))
            self.result_layout.addWidget(prob_title)

            prob = sorted(probabilities.keys())[0]
            prob = probabilities[prob]
            prob_label = QLabel(f"No heart disease: {prob:.2%}")
            prob_label.setFont(QFont("Arial", 12))
            self.result_layout.addWidget(prob_label)


            for class_num in sorted(probabilities.keys())[1:5]:
                prob = probabilities[class_num]
                prob_label = QLabel(f"Severity level {class_num}: {prob:.2%}")
                prob_label.setFont(QFont("Arial", 12))
                self.result_layout.addWidget(prob_label)

        except ValueError:
            error_label = QLabel("Please enter valid numeric values for all fields.")
            error_label.setFont(QFont("Arial", 14))
            error_label.setStyleSheet("color: #FF0000;")
            self.result_layout.addWidget(error_label)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeartDiseaseApp()
    window.show()
    sys.exit(app.exec())