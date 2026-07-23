from PySide6.QtCore import Signal

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
)


class FeatureCard(QWidget):

    clicked = Signal()

    def __init__(self, icon, title, description):
        super().__init__()

        layout = QVBoxLayout()

        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(12)

        header_layout = QHBoxLayout()

        # ==========================
        # Icon + Title
        # ==========================

        title_label = QLabel(f"{icon}  {title}")

        title_label.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
        """)

        # ==========================
        # Description
        # ==========================

        desc_label = QLabel(description)

        desc_label.setStyleSheet("""
            color:gray;
            font-size:13px;
        """)

        # ==========================
        # Button
        # ==========================

        open_button = QPushButton("Open")

        open_button.setFixedSize(90, 32)
        open_button.clicked.connect(self.clicked)

        open_button.setStyleSheet("""
QPushButton{

    border:none;

    background:#2563eb;

    color:white;

    border-radius:6px;

    padding:5px 12px;

}

QPushButton:hover{

    background:#1d4ed8;

}
""")

        # ==========================
        # Layout
        # ==========================

        header_layout.addWidget(title_label)

        header_layout.addStretch()

        header_layout.addWidget(open_button)

        layout.addLayout(header_layout)
        layout.addWidget(desc_label)

        self.setLayout(layout)

        self.setStyleSheet("""
            QWidget{
                background:#2b2b2b;
                border:1px solid #3d3d3d;
                border-radius:12px;
            }
        """)