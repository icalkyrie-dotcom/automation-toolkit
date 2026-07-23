from PySide6.QtCore import Signal

from PySide6.QtWidgets import (
    QWidget,
    QPushButton,
    QVBoxLayout
)


class Sidebar(QWidget):

    home_clicked = Signal()
    excel_clicked = Signal()
    pdf_clicked = Signal()
    report_clicked = Signal()
    file_clicked = Signal()

    def __init__(self):
        super().__init__()
        self.setFixedWidth(260)

        layout = QVBoxLayout()

        layout.setContentsMargins( 15,20,15,20)
        layout.setSpacing(10)

        buttons = [
            ("🏠 Home", "home"),
            ("📊 Excel Automation", "excel"),
            ("📄 PDF Automation", "pdf"),
            ("📑 Report Generator", "report"),
            ("📁 File Management", "file"),
        ]

        for text, page in buttons:

            button = QPushButton(text)

            button.setMinimumHeight(42)

            button.setStyleSheet("""
QPushButton{
    text-align:left;
    padding-left:18px;
    border:none;
    border-radius:8px;
    font-size:14px;
}

QPushButton:hover{
    background:#3b82f6;
    color:white;
}
""")

            if page == "home":
                button.clicked.connect(
                    self.home_clicked
                )

            elif page == "excel":
                button.clicked.connect(self.excel_clicked)

            elif page == "pdf":
                button.clicked.connect(self.pdf_clicked)

            elif page == "report":
                button.clicked.connect(self.report_clicked)

            elif page == "file":
                button.clicked.connect(self.file_clicked)

            layout.addWidget(button)

        layout.addStretch()

        self.setLayout(layout)