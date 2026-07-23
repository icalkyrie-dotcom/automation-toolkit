from openpyxl import Workbook, load_workbook


class RemoveDuplicate:

    def __init__(

        self,

        input_file,

        output_file,

        column_name,

    ):

        self.input_file = input_file

        self.output_file = output_file

        self.column_name = column_name

    def get_headers(self):

        workbook = load_workbook(self.input_file)

        sheet = workbook.active

        headers = []

        for cell in sheet[1]:

            headers.append(cell.value)

        return headers

    def remove(self):

        workbook = load_workbook(self.input_file)

        sheet = workbook.active

        headers = [

            cell.value

            for cell in sheet[1]

        ]

        column_index = headers.index(

            self.column_name

        )

        seen = set()

        rows_to_keep = [headers]

        for row in sheet.iter_rows(

            min_row=2,

            values_only=True

        ):

            value = row[column_index]

            if value not in seen:

                seen.add(value)

                rows_to_keep.append(row)

        new_workbook = Workbook()

        new_sheet = new_workbook.active

        for row in rows_to_keep:

            new_sheet.append(row)

        new_workbook.save(self.output_file)

        return self.output_file