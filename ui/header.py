from PySide6.QtWidgets import QWidget, QLabel, QHBoxLayout


class Header(QWidget):

    def __init__(self):
        super().__init__()

        layout = QHBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # Title
        title = QLabel("Automation Toolkit")
        title.setStyleSheet("""
            font-size: 22px;
            font-weight: bold;
        """)

        # Version
        version = QLabel("v1.0.0")
        version.setStyleSheet("""
            color: gray;
        """)

        layout.addWidget(title)
        layout.addStretch()
        layout.addWidget(version)

        self.setLayout(layout)