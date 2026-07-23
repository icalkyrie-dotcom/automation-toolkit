from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout


class HomePage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)

        # =========================
        # Title
        # =========================

        title = QLabel("👋 Welcome")

        title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
        """)

        # =========================
        # Description
        # =========================

        description = QLabel(
            "Automation Toolkit helps automate repetitive engineering tasks.\n\n"
            "Select a module from the sidebar to get started."
        )

        description.setStyleSheet("""
            font-size: 15px;
            color: gray;
        """)

        # =========================
        # Layout
        # =========================

        layout.addStretch()

        layout.addWidget(title)

        layout.addWidget(description)

        layout.addStretch()

        self.setLayout(layout)