import sys
from PyQt5.QtWidgets import QApplication
from controller import Controller
from view import MainView

def main():
    app = QApplication(sys.argv)

    controller = Controller()
    window = MainView(controller)

    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()