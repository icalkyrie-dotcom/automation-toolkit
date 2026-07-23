from pages.base_page import BasePage


class FilePage(BasePage):

    def __init__(self):
        super().__init__(
            "📁 File Management",
            "Manage and organize your files."
        )