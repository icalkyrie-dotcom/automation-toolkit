from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout


class BasePage(QWidget):

    def __init__(self, title: str, description: str):
        super().__init__()

        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)

        self.title = QLabel(title)
        self.title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
        """)

        self.description = QLabel(description)
        self.description.setStyleSheet("""
            font-size:15px;
            color:gray;
        """)

        layout.addWidget(self.title)
        layout.addWidget(self.description)
        layout.addStretch()

        self.setLayout(layout)