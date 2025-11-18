import sys
from PyQt6.QtWidgets import (QApplication, QWidget, QGridLayout, QLabel, QLineEdit, QPushButton, QComboBox)


class SpeedCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Speed Calculator")
        self.resize(400, 100)

        #create widget
        distance = QLabel("Distance")
        self.distance_input = QLineEdit()
        hour = QLabel("Hour")
        self.hour_input = QLineEdit()
        self.submit = QPushButton("Submit")
        self.result = QLabel("")
        self.combo_box = QComboBox()
        self.combo_box.addItems(["km/hr", "miles/hr"])

        #create GridLayout
        grid_layout = QGridLayout()


        grid_layout.addWidget(distance, 0, 0)
        grid_layout.addWidget(self.distance_input, 0, 1)
        grid_layout.addWidget(hour, 1, 0)
        grid_layout.addWidget(self.hour_input, 1, 1)
        grid_layout.addWidget(self.combo_box, 2, 0, 1, 2)
        grid_layout.addWidget(self.submit, 3, 0, 1, 2)
        grid_layout.addWidget(self.result, 4, 0, 1, 2)

        #set grid layout
        self.setLayout(grid_layout)

        #connection
        self.submit.clicked.connect(self.calculate)
        

    def calculate(self):
        self.speed = int(self.distance_input.text()) / int(self.hour_input.text())
        self.result.setText(f"Speed is {self.speed} {self.combo_box.currentText()}")

if __name__=="__main__":
    app = QApplication(sys.argv)
    speed = SpeedCalculator()
    speed.show()
    sys.exit(app.exec())
