from PySide6.QtCore import Signal

from modules.excel.merge_workbook import MergeWorkbook

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QListWidget,
    QHBoxLayout,
    QLineEdit,
    QFrame,
    QFileDialog,
    QMessageBox
)


class MergeWorkbookPage(QWidget):

    back_requested = Signal()

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        layout.setContentsMargins(40,40,40,40)

        title = QLabel("📑 Merge Workbook")

        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
        """)

        description = QLabel(
            "Merge multiple Excel workbooks into a single workbook."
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

        line1 = QFrame()
        line1.setFrameShape(QFrame.HLine)
        layout.addWidget(line1)

        section = QLabel("Selected Files")
        section.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
        """)
        layout.addWidget(section)

        self.file_list = QListWidget()
        self.file_list.setMinimumHeight(180)
        layout.addWidget(self.file_list)

        button_layout = QHBoxLayout()

        self.add_button = QPushButton("Add Files")
        self.remove_button = QPushButton("Remove Selected")

        self.add_button.clicked.connect(
            self.add_files
        )

        self.remove_button.clicked.connect(
            self.remove_selected
        )

        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.remove_button)

        layout.addLayout(button_layout)

        line2 = QFrame()
        line2.setFrameShape(QFrame.HLine)
        layout.addWidget(line2)

        output_title = QLabel("Output File")
        output_title.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
        """)
        layout.addWidget(output_title)

        output_layout = QHBoxLayout()

        self.output_path = QLineEdit()
        self.output_path.setPlaceholderText("Choose output file...")

        self.browse_button = QPushButton("Browse")

        self.browse_button.clicked.connect(
            self.choose_output
        )

        output_layout.addWidget(self.output_path)
        output_layout.addWidget(self.browse_button)

        layout.addLayout(output_layout)

        line3 = QFrame()
        line3.setFrameShape(QFrame.HLine)
        layout.addWidget(line3)

        self.merge_button = QPushButton("Merge Workbook")
        self.merge_button.setMinimumHeight(45)

        self.merge_button.clicked.connect(
            self.merge_files
        )

        layout.addWidget(self.merge_button)

        layout.addStretch()

        self.setLayout(layout)

    def add_files(self):

        files, _ = QFileDialog.getOpenFileNames(

            self,

            "Select Excel Files",

            "",

            "Excel Files (*.xlsx *.xls)"

        )

        if files:

            for file in files:

                self.file_list.addItem(file)

    def remove_selected(self):

        item = self.file_list.currentRow()

        if item >= 0:

            self.file_list.takeItem(item)

    def choose_output(self):

        file_path, _ = QFileDialog.getSaveFileName(

            self,

            "Save Merged Workbook",

            "merged.xlsx",

            "Excel Files (*.xlsx)"

        )

        if file_path:

            self.output_path.setText(file_path)

    def merge_files(self):

        input_files = []

        for index in range(self.file_list.count()):

            input_files.append(
                self.file_list.item(index).text()
            )

        output_file = self.output_path.text()

        reply = QMessageBox.question(
            self,
            "Confirm Merge",
            f"Merge {len(input_files)} workbook(s)?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply != QMessageBox.Yes:
            return

        self.merge_button.setEnabled(False)

        try:
            merger = MergeWorkbook(
                input_files,
                output_file
            )

            merger.merge()

            QMessageBox.information(
                self,
                "Success",
                "Workbook merged successfully!"
            )

            self.file_list.clear()
            self.output_path.clear()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Error",
                str(error)
            )

        finally:
            self.merge_button.setEnabled(True)