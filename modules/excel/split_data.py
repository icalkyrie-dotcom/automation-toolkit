import os
from collections import defaultdict

from openpyxl import (
    load_workbook,
    Workbook,
)


class SplitData:

    def __init__(
        self,
        input_file,
        output_folder,
        column_name,
    ):
        self.input_file = input_file
        self.output_folder = output_folder
        self.column_name = column_name

    def get_headers(self):

        workbook = load_workbook(self.input_file)

        try:
            sheet = workbook.active

            headers = []

            for cell in sheet[1]:
                headers.append(cell.value)

            return headers

        finally:
            workbook.close()

    def split(self):

        workbook = load_workbook(self.input_file)

        try:

            sheet = workbook.active

            headers = [
                cell.value
                for cell in sheet[1]
            ]

            column_index = headers.index(
                self.column_name
            )

            groups = defaultdict(list)

            for row in sheet.iter_rows(
                min_row=2,
                values_only=True,
            ):

                key = row[column_index]

                groups[key].append(row)

            for key, rows in groups.items():

                new_workbook = Workbook()

                new_sheet = new_workbook.active

                new_sheet.append(headers)

                for row in rows:
                    new_sheet.append(row)

                # Hindari karakter ilegal pada nama file Windows
                safe_name = str(key)

                for char in r'\/:*?"<>|':
                    safe_name = safe_name.replace(char, "_")

                file_name = f"{safe_name}.xlsx"

                output_path = os.path.join(
                    self.output_folder,
                    file_name,
                )

                new_workbook.save(output_path)
                new_workbook.close()

            return len(groups)

        finally:
            workbook.close()