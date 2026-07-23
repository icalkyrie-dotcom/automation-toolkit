from pages.base_page import BasePage


class ReportPage(BasePage):

    def __init__(self):
        super().__init__(
            "📑 Report Generator",
            "Generate reports automatically."
        )