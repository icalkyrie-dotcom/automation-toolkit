from PySide6.QtCore import Signal

from modules.excel.remove_duplicate import RemoveDuplicate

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


class RemoveDuplicatePage(QWidget):

    back_requested = Signal()

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        layout.setContentsMargins(40, 40, 40, 40)

        title = QLabel("🧹 Remove Duplicate")

        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
        """)

        description = QLabel(
            "Remove duplicate rows safely."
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

        input_title = QLabel("Input File")
        input_title.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
        """)

        input_layout = QHBoxLayout()

        self.input_path = QLineEdit()
        self.input_path.setPlaceholderText("Choose Excel file...")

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

        output_title = QLabel("Output File")
        output_title.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
        """)

        output_layout = QHBoxLayout()

        self.output_path = QLineEdit()
        self.output_path.setPlaceholderText("Choose output file...")

        self.output_button = QPushButton("Browse")

        self.output_button.clicked.connect(
            self.choose_output_file
        )

        output_layout.addWidget(self.output_path)
        output_layout.addWidget(self.output_button)

        layout.addWidget(output_title)
        layout.addLayout(output_layout)

        line4 = QFrame()
        line4.setFrameShape(QFrame.HLine)
        layout.addWidget(line4)

        self.remove_button = QPushButton("Remove Duplicate")
        self.remove_button.setMinimumHeight(45)
        self.remove_button.clicked.connect(self.remove_duplicates)

        layout.addWidget(self.remove_button)

        layout.addStretch()

        self.setLayout(layout)

    def choose_input_file(self):

        file_path, _ = QFileDialog.getOpenFileName(

            self,

            "Select Excel File",

            "",

            "Excel Files (*.xlsx *.xls)"

        )

        if file_path:

            self.input_path.setText(file_path)

            reader = RemoveDuplicate(
                file_path,
                self.output_path.text(),
                self.column_box.currentText(),
            )

            headers = reader.get_headers()

            self.column_box.clear()

            for header in headers:

                self.column_box.addItem(header)

    def choose_output_file(self):

        file_path, _ = QFileDialog.getSaveFileName(

            self,

            "Save Output File",

            "removed_duplicate.xlsx",

            "Excel Files (*.xlsx)"

        )

        if file_path:

            self.output_path.setText(file_path)

    def remove_duplicates(self):

        input_file = self.input_path.text().strip()

        output_file = self.output_path.text().strip()

        column_name = self.column_box.currentText()

        if not input_file or not output_file or column_name == "Select Column":

            QMessageBox.warning(
                self,
                "Missing Data",
                "Please choose an input file, output file, and column.",
            )

            return

        self.remove_button.setEnabled(False)

        try:

            processor = RemoveDuplicate(
                input_file,
                output_file,
                column_name,
            )

            saved_path = processor.remove()

            QMessageBox.information(
                self,
                "Success",
                f"Duplicate rows removed successfully.\nSaved to: {saved_path}",
            )

        except Exception as error:

            QMessageBox.critical(
                self,
                "Error",
                str(error),
            )

        finally:

            self.remove_button.setEnabled(True)


def remove_duplicate(self):

    # STEP 9.4 - Validasi Input File
    if not self.input_path.text():

        QMessageBox.warning(

            self,

            "Warning",

            "Please select an input Excel file."

        )

        return

    if not self.output_path.text():

        QMessageBox.warning(

            self,

            "Warning",

            "Please select an output file."

        )

        return

    if self.column_box.count() == 0:

        QMessageBox.warning(

            self,

            "Warning",

            "No column available."

        )

        return

    input_file = self.input_path.text()

    output_file = self.output_path.text()

    column = self.column_box.currentText()

    try:

        remover = RemoveDuplicate(

            input_file,

            output_file,

            column

        )

        remover.remove()

        QMessageBox.information(

            self,

            "Success",

            "Duplicate rows removed successfully!"

        )

    except Exception as e:

        QMessageBox.critical(

            self,

            "Error",

            str(e)

        )