
from PyQt6.QtWidgets import *
from gui_final_1 import *
import csv

class Logic(QMainWindow, Ui_vote_menu):
    def __init__(self ):
        super().__init__()
        self.setupUi(self)


        self.john_vote1 =  self.john_vote
        self.jane_vote1 = self.jane_vote
        self.x = 0
        self.y = 0
        self.symbol = self.lineEdit

        self.submit_vote.clicked.connect(self.votes)
        self.pushButton_2.clicked.connect(self.submit)


    def submit(self):
        """
               This fucntion grabs the amount of vote the user name 
               :return: 
               """""


        try:

                if self.symbol.text() and self.symbol.text().isalpha():

                    self.text_and_error.setPlainText(
                        f'your symbol is {self.symbol.text()} you voted for jane {self.x}, you voted for john {self.y}')
                    with open("data.csv", 'w') as csvfile:
                        csvwriter = csv.writer(csvfile)
                        csvwriter.writerow([self.symbol.text(), self.x, self.y])
                    self.x = 0
                    self.y = 0
                else:
                    raise ValueError

        except ValueError:
                self.text_and_error.setPlainText("please put in name into the text box")







    def votes(self):
        """
        this code get a person vote and see if they did not vote properly
        :param jane_vote1: the button for voting for Jane
        :param john_vote1: the button for voting for John
        :param x: the variable used to count Jane 
        :param y: the number of votes for John
        :param text_and_error: the area for error codes and final results
        """
        self.text_and_error.setPlainText("")
        try:
            if self.jane_vote1.isChecked():
                self.x += 1

                # Uncheck the radio button after recording the vote.
                self.jane_vote.setAutoExclusive(False)
                self.jane_vote.setChecked(False)
                self.jane_vote.setAutoExclusive(True)

            elif self.john_vote1.isChecked():
                self.y += 1

                # Uncheck the radio button after recording the vote.
                self.john_vote.setAutoExclusive(False)
                self.john_vote.setChecked(False)
                self.john_vote.setAutoExclusive(True)

            else:
                raise ValueError

        except ValueError:
            self.text_and_error.setPlainText("please vote for john or jane")

        # self.grade_1.clicked.connect(True)



