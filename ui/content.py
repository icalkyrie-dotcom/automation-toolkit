from PySide6.QtWidgets import QWidget, QVBoxLayout, QStackedWidget

from pages.excel_page import ExcelPage
from pages.file_page import FilePage
from pages.home_page import HomePage
from pages.merge_workbook_page import MergeWorkbookPage
from pages.pdf_page import PdfPage
from pages.remove_duplicate_page import RemoveDuplicatePage
from pages.report_page import ReportPage
from pages.split_data_page import SplitDataPage
from pages.summary_page import SummaryPage


class Content(QWidget):

    def __init__(self):
        super().__init__()

        # ==========================
        # Main Layout
        # ==========================

        layout = QVBoxLayout()

        layout.setContentsMargins(0, 0, 0, 0)

        # ==========================
        # Page Container
        # ==========================

        self.stack = QStackedWidget()

        # ==========================
        # Add Pages
        # ==========================

        # Home
        self.home_page = HomePage()
        self.stack.addWidget(self.home_page)

        # Excel
        self.excel_page = ExcelPage()
        self.stack.addWidget(self.excel_page)

        # Merge Workbook
        self.merge_page = MergeWorkbookPage()
        self.stack.addWidget(self.merge_page)

        # Remove Duplicate
        self.remove_page = RemoveDuplicatePage()
        self.stack.addWidget(self.remove_page)

        # Split Data
        self.split_page = SplitDataPage()
        self.stack.addWidget(self.split_page)

        # Summary
        self.summary_page = SummaryPage()
        self.stack.addWidget(self.summary_page)

        # PDF
        self.pdf_page = PdfPage()
        self.stack.addWidget(self.pdf_page)

        # Report
        self.report_page = ReportPage()
        self.stack.addWidget(self.report_page)

        # File
        self.file_page = FilePage()
        self.stack.addWidget(self.file_page)

        # ==========================
        # Layout
        # ==========================

        layout.addWidget(self.stack)

        self.setLayout(layout)

    def show_home(self):
        self.stack.setCurrentWidget(self.home_page)

    def show_excel(self):
        self.stack.setCurrentWidget(self.excel_page)

    def show_merge_workbook(self):
        self.stack.setCurrentWidget(
            self.merge_page
        )

    def show_remove_duplicate(self):
        self.stack.setCurrentWidget(self.remove_page)

    def show_split_data(self):
        self.stack.setCurrentWidget(self.split_page)

    def show_summary(self):
        self.stack.setCurrentWidget(self.summary_page)

    def show_pdf(self):
        self.stack.setCurrentWidget(self.pdf_page)

    def show_report(self):
        self.stack.setCurrentWidget(self.report_page)

    def show_file(self):
        self.stack.setCurrentWidget(self.file_page)