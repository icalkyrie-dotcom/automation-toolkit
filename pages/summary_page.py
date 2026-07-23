from PySide6.QtCore import Signal

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QPushButton
)


class SummaryPage(QWidget):

    back_requested = Signal()

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        layout.setContentsMargins(40, 40, 40, 40)

        title = QLabel("📊 Summary Report")

        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
        """)

        description = QLabel(
            "Generate workbook statistics."
        )

        description.setStyleSheet("""
            color:gray;
            font-size:15px;
        """)

        back_button = QPushButton("← Back")

        back_button.setFixedWidth(120)

        back_button.clicked.connect(
            self.back_requested.emit
        )

        layout.addWidget(title)
        layout.addWidget(description)
        layout.addWidget(back_button)

        layout.addStretch()

        self.setLayout(layout)
