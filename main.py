import sys
from PyQt5.QtWidgets import QApplication , QWidget , QLabel , QPushButton , QLineEdit , QVBoxLayout , QGridLayout
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt

class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("Calculator")
        self.setWindowIcon(QIcon("logoforcalc.png"))
        self.setWindowFlags(Qt.Window | Qt.CustomizeWindowHint | Qt.WindowMinimizeButtonHint | Qt.WindowCloseButtonHint)
        self.setFixedSize(300,200)
        #Widgets
        self.op_line = QLineEdit(self)
        self.onebtn = QPushButton("1",self)
        self.twobtn = QPushButton("2",self)
        self.threebtn = QPushButton("3",self)
        self.fourbtn = QPushButton("4",self)
        self.fivebtn = QPushButton("5",self)
        self.sixbtn = QPushButton("6",self)
        self.sevenbtn = QPushButton("7",self)
        self.eightbtn = QPushButton("8",self)
        self.ninebtn = QPushButton("9",self)
        self.plusbtn = QPushButton("+",self)
        self.subbtn = QPushButton("-",self)
        self.equalbtn = QPushButton("=",self)
        self.divbtn = QPushButton("/",self)
        self.mulbtn = QPushButton("*",self)
        self.zerobtn = QPushButton("0",self)
        self.clearbtn = QPushButton("C",self)

                
        for btn in [self.onebtn, self.twobtn, self.threebtn, self.fourbtn, self.fivebtn,
                    self.sixbtn, self.sevenbtn, self.eightbtn, self.ninebtn, self.zerobtn,
                    self.plusbtn, self.subbtn, self.mulbtn, self.divbtn]:
            btn.clicked.connect(lambda checked, b=btn: self.button_clicked(b.text()))

        
        self.equalbtn.clicked.connect(self.evaluate_expression)
        self.clearbtn.clicked.connect(self.clear)



        self.initUI()

    def initUI(self):

        #layout

        vbox = QVBoxLayout()
        vbox.addWidget(self.op_line)
        grid = QGridLayout()
        grid.addWidget(self.onebtn , 0,0)
        grid.addWidget(self.twobtn, 0,1)
        grid.addWidget(self.threebtn , 0,2)
        grid.addWidget(self.fourbtn , 1,0)
        grid.addWidget(self.fivebtn , 1,1)
        grid.addWidget(self.sixbtn , 1,2)
        grid.addWidget(self.sevenbtn , 2,0)
        grid.addWidget(self.eightbtn , 2,1)
        grid.addWidget(self.ninebtn , 2,2)
        grid.addWidget(self.plusbtn , 0,3,)
        grid.addWidget(self.subbtn , 1,3)
        grid.addWidget(self.mulbtn , 2,3)
        grid.addWidget(self.zerobtn , 3,1)
        grid.addWidget(self.divbtn , 3,2)
        grid.addWidget(self.equalbtn , 3,3)
        grid.addWidget(self.clearbtn , 3,0)


        self.setLayout(vbox)
        vbox.addLayout(grid)
        
        #CSS
        self.setStyleSheet("""
QPushButton,QLineEdit{
                                
                           font-family : arial;
                           font-weight:bold;
                           font-size:20px;

                           
                         
                           }

""")
    def button_clicked(self, value):
       
        current_text = self.op_line.text()
        self.op_line.setText(current_text + value)

    def evaluate_expression(self):
        try:
            result = str(eval(self.op_line.text()))
            self.op_line.setText(result)
        except Exception:
            self.op_line.setText("Error")
    def clear(self):
        self.op_line.clear()

        
if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = Calculator()
    win.show()
    sys.exit(app.exec_())
