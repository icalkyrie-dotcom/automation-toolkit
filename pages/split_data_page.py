from PySide6.QtCore import Signal

from modules.excel.split_data import SplitData

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QLineEdit,
    QComboBox,
    QFrame,
    QFileDialog,
    QMessageBox,
)


class SplitDataPage(QWidget):

    back_requested = Signal()

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)

        title = QLabel("✂️ Split Data")
        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
        """)

        description = QLabel(
            "Split workbook into multiple Excel files."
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

        # ==========================
        # Input File
        # ==========================

        input_title = QLabel("Input File")
        input_title.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
        """)

        input_layout = QHBoxLayout()

        self.input_path = QLineEdit()
        self.input_path.setPlaceholderText(
            "Choose Excel file..."
        )

        self.input_button = QPushButton("Browse")
        self.input_button.clicked.connect(
            self.choose_input_file
        )

        input_layout.addWidget(self.input_path)
        input_layout.addWidget(self.input_button)

        layout.addWidget(input_title)
        layout.addLayout(input_layout)

        line2 = QFrame()
        line2.setFrameShape(QFrame.HLine)
        layout.addWidget(line2)

        # ==========================
        # Column
        # ==========================

        column_title = QLabel("Column")
        column_title.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
        """)

        self.column_box = QComboBox()
        self.column_box.addItem("Select Column")

        layout.addWidget(column_title)
        layout.addWidget(self.column_box)

        line3 = QFrame()
        line3.setFrameShape(QFrame.HLine)
        layout.addWidget(line3)

        # ==========================
        # Output Folder
        # ==========================

        output_title = QLabel("Output Folder")
        output_title.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
        """)

        output_layout = QHBoxLayout()

        self.output_folder = QLineEdit()
        self.output_folder.setPlaceholderText(
            "Choose output folder..."
        )

        self.output_button = QPushButton("Browse")
        self.output_button.clicked.connect(
            self.choose_output_folder
        )

        output_layout.addWidget(self.output_folder)
        output_layout.addWidget(self.output_button)

        layout.addWidget(output_title)
        layout.addLayout(output_layout)

        line4 = QFrame()
        line4.setFrameShape(QFrame.HLine)
        layout.addWidget(line4)

        # ==========================
        # Split Button
        # ==========================

        self.split_button = QPushButton("Split Data")
        self.split_button.setMinimumHeight(45)
        self.split_button.clicked.connect(
            self.split_data
        )

        layout.addWidget(self.split_button)

        layout.addStretch()

        self.setLayout(layout)

    def choose_input_file(self):

        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Excel File",
            "",
            "Excel Files (*.xlsx *.xls)",
        )

        if not file_path:
            return

        self.input_path.setText(file_path)

        reader = SplitData(
            file_path,
            "",
            "",
        )

        headers = reader.get_headers()

        self.column_box.clear()

        self.column_box.addItems(headers)

    def choose_output_folder(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Output Folder",
        )

        if folder:
            self.output_folder.setText(folder)

    def split_data(self):

        input_file = self.input_path.text().strip()
        output_folder = self.output_folder.text().strip()
        column = self.column_box.currentText()

        if not input_file:

            QMessageBox.warning(
                self,
                "Warning",
                "Please select an input Excel file.",
            )

            return

        if not output_folder:

            QMessageBox.warning(
                self,
                "Warning",
                "Please select an output folder.",
            )

            return

        if not column:

            QMessageBox.warning(
                self,
                "Warning",
                "Please select a column.",
            )

            return

        self.split_button.setEnabled(False)

        try:

            splitter = SplitData(
                input_file,
                output_folder,
                column,
            )

            total_files = splitter.split()

            QMessageBox.information(
                self,
                "Success",
                f"Workbook split successfully!\n\n"
                f"{total_files} files created.",
            )

        except Exception as error:

            QMessageBox.critical(
                self,
                "Error",
                str(error),
            )

        finally:

            self.split_button.setEnabled(True)