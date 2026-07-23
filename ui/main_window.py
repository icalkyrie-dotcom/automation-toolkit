from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout
)

from ui.header import Header
from ui.sidebar import Sidebar
from ui.content import Content
from ui.statusbar import StatusBar


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        # Window Configuration
        self.setWindowTitle("Automation Toolkit")
        self.resize(1200, 700)

        # Main Widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # ==========================
        # Main Layout
        # ==========================

        main_layout = QVBoxLayout()

        # Header
        self.header = Header()
        main_layout.addWidget(self.header)

        # ==========================
        # Body Layout
        # ==========================

        body_layout = QHBoxLayout()

        # Sidebar
        self.sidebar = Sidebar()

        # Content
        self.content = Content()

        # ==========================
        # Sidebar Signals
        # ==========================

        self.sidebar.home_clicked.connect(
            self.content.show_home
        )

        self.sidebar.excel_clicked.connect(
            self.content.show_excel
        )

        self.sidebar.pdf_clicked.connect(
            self.content.show_pdf
        )

        self.sidebar.report_clicked.connect(
            self.content.show_report
        )

        self.sidebar.file_clicked.connect(
            self.content.show_file
        )

        # ==========================
        # Excel Module Signals
        # ==========================

        self.content.excel_page.open_merge_requested.connect(
            self.content.show_merge_workbook
        )

        self.content.excel_page.open_duplicate_requested.connect(
            self.content.show_remove_duplicate
        )

        self.content.excel_page.open_split_requested.connect(
            self.content.show_split_data
        )

        self.content.excel_page.open_summary_requested.connect(
            self.content.show_summary
        )

        self.content.merge_page.back_requested.connect(
            self.content.show_excel
        )

        self.content.remove_page.back_requested.connect(
            self.content.show_excel
        )

        self.content.split_page.back_requested.connect(
            self.content.show_excel
        )

        self.content.summary_page.back_requested.connect(
            self.content.show_excel
        )

        body_layout.addWidget(self.sidebar)
        body_layout.addWidget(self.content)

        # Sidebar : Content = 1 : 4
        body_layout.setStretch(0, 1)
        body_layout.setStretch(1, 4)

        main_layout.addLayout(body_layout)

        # ==========================
        # Status Bar
        # ==========================

        self.status = StatusBar()
        main_layout.addWidget(self.status)

        # Apply Layout
        central_widget.setLayout(main_layout)