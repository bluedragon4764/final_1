from PyQt6.QtWidgets import *
from untitled1 import *
import csv
class GradeLogic(QMainWindow, Ui_MainWindow):
    def __init__(self, ):
        super().__init__()


        self.setupUi(self)
        self.low = self.plainTextEdit_8  # low
        self.high = self.plainTextEdit_9  # high
        self.mid = self.plainTextEdit_7  # mid
        self.plainTextEdit_2 = self.plainTextEdit_2  # error
        self.name = self.name
        self.grade1 = self.grade_1
        self.grade2 = self.grade_2
        self.grade3 = self.grade_3
        self.grade4 = self.lineEdit_6
        self.pushButton_2.clicked.connect(self.submit1)
        self.pushButton.clicked.connect(self.submit)
        self.text_and_error = self.plainTextEdit_2

    def submit(self):

        grades = []

        for grade in [self.grade1, self.grade2, self.grade3, self.grade4]:
            txt = grade.text().strip()
            if txt:
                try:
                    grades.append(float(txt))
                except ValueError:
                    self.text_and_error.setPlainText("please put a number.")
                    return


        grades.sort()

        n = len(grades)

        if n == 0:
            self.text_and_error.setPlainText("No grades entered.")
            return

        low = grades[0]
        high = grades[-1]

        if n >= 3:
            mid = sum(grades[1:-1]) / (n - 2)
        elif n == 2:
            mid = sum(grades) / 2
        else:
            mid = grades[0]


        self.low.setPlainText(str(low))
        self.high.setPlainText(str(high))
        self.mid.setPlainText(str(mid))

        self.text_and_error.setPlainText(f"Low={low}, Mid={mid}, High={high}")




        with open("data.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["name", "low", "mid", "high"])
            writer.writerow([self.name.text(), low, mid, high])







    def submit1(self):
     try:
        attemps = int(self.attemps.text().strip())
        if self.name and self.name.isalpha():
            name = self.name.text().strip()
        else:
            raise ValueError



        if attemps == 1:
            self.grade1.setEnabled(True)
        elif attemps == 2:
            self.grade1.setEnabled(True)
            self.grade2.setEnabled(True)
        elif attemps == 3:
            self.grade1.setEnabled(True)
            self.grade2.setEnabled(True)
            self.grade3.setEnabled(True)
        elif attemps == 4:
            self.grade1.setEnabled(True)
            self.grade2.setEnabled(True)
            self.grade3.setEnabled(True)
            self.grade4.setEnabled(True)

     except ValueError:
         self.text_and_error.setPlainText("Please the proper letter or number")
         return




    def __str__(self):
        return f' low = {self.low} high = {self.high} median ={self.mid}  '





