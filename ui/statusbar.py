from PySide6.QtWidgets import QWidget, QLabel, QHBoxLayout


class StatusBar(QWidget):

    def __init__(self):
        super().__init__()

        layout = QHBoxLayout()
        layout.setContentsMargins(15, 8, 15, 8)
        layout.setSpacing(10)

        status = QLabel("🟢 Ready")
        status.setStyleSheet("""
    font-size: 13px;
    color: #4CAF50;
""")

        layout.addWidget(status)

        layout.addStretch()

        self.setLayout(layout)