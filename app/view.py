from PyQt5.QtWidgets import (
    QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton,
    QTableWidget, QTableWidgetItem,
    QMessageBox
)

class MainView(QMainWindow):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.selected_id = None

        self.setWindowTitle("CRUD nitai")
        self.setGeometry(200, 200, 700, 400)

        self.init_ui()
        self.load_data()

    def init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout()

        # Inputs
        form = QHBoxLayout()

        self.name_input = QLineEdit()
        self.age_input = QLineEdit()
        self.email_input = QLineEdit()

        self.name_input.setPlaceholderText("Name")
        self.age_input.setPlaceholderText("Age")
        self.email_input.setPlaceholderText("Email")

        form.addWidget(self.name_input)
        form.addWidget(self.age_input)
        form.addWidget(self.email_input)

        layout.addLayout(form)

        # Buttons
        btns = QHBoxLayout()

        add_btn = QPushButton("Add")
        update_btn = QPushButton("Update")
        delete_btn = QPushButton("Delete")
        clear_btn = QPushButton("Clear")

        add_btn.clicked.connect(self.add_user)
        update_btn.clicked.connect(self.update_user)
        delete_btn.clicked.connect(self.delete_user)
        clear_btn.clicked.connect(self.clear_inputs)

        btns.addWidget(add_btn)
        btns.addWidget(update_btn)
        btns.addWidget(delete_btn)
        btns.addWidget(clear_btn)

        layout.addLayout(btns)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Age", "Email"])
        self.table.cellClicked.connect(self.row_selected)

        layout.addWidget(self.table)

        central.setLayout(layout)

    # ======================
    # UI LOGIC
    # ======================

    def load_data(self):
        data = self.controller.get_users()
        self.table.setRowCount(0)

        for row in data:
            r = self.table.rowCount()
            self.table.insertRow(r)
            for c, value in enumerate(row):
                self.table.setItem(r, c, QTableWidgetItem(str(value)))

    def add_user(self):
        self.controller.add_user(
            self.name_input.text(),
            self.age_input.text(),
            self.email_input.text()
        )
        self.load_data()
        self.clear_inputs()

    def update_user(self):
        if not self.selected_id:
            QMessageBox.warning(self, "Error", "Select a row first")
            return

        self.controller.update_user(
            self.selected_id,
            self.name_input.text(),
            self.age_input.text(),
            self.email_input.text()
        )

        self.load_data()
        self.clear_inputs()

    def delete_user(self):
        if not self.selected_id:
            QMessageBox.warning(self, "Error", "Select a row first")
            return

        self.controller.delete_user(self.selected_id)
        self.load_data()
        self.clear_inputs()

    def clear_inputs(self):
        self.name_input.clear()
        self.age_input.clear()
        self.email_input.clear()
        self.selected_id = None

    def row_selected(self, row, col):
        self.selected_id = int(self.table.item(row, 0).text())
        self.name_input.setText(self.table.item(row, 1).text())
        self.age_input.setText(self.table.item(row, 2).text())
        self.email_input.setText(self.table.item(row, 3).text())