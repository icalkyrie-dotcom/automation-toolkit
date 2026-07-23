from openpyxl import load_workbook
from openpyxl import Workbook


class MergeWorkbook:

    def __init__(self, input_files, output_file):

        self.input_files = input_files

        self.output_file = output_file

    def merge(self):

        workbook = Workbook()

        worksheet = workbook.active

        first_file = True

        for file in self.input_files:

            source_workbook = load_workbook(file)

            source_sheet = source_workbook.active

            start_row = 1 if first_file else 2

            for row in source_sheet.iter_rows(
                min_row=start_row,
                values_only=True
            ):

                worksheet.append(row)

            first_file = False

        workbook.save(self.output_file)