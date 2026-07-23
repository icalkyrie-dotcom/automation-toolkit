from PySide6.QtCore import Signal

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QScrollArea
)
from ui.widgets.feature_card import FeatureCard

class ExcelPage(QWidget):

    open_merge_requested = Signal()
    open_duplicate_requested = Signal()
    open_split_requested = Signal()
    open_summary_requested = Signal()

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)

        # ==================================
        # Scroll Area
        # ==================================

        scroll = QScrollArea()

        scroll.setWidgetResizable(True)

        # ==================================
        # Scroll Container
        # ==================================

        scroll_widget = QWidget()

        scroll_layout = QVBoxLayout()

        scroll_layout.setContentsMargins(40, 40, 40, 40)

        scroll_layout.setSpacing(20)

        # ==========================
        # Title
        # ==========================

        title = QLabel("📊 Excel Automation")
        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
        """)

        # ==========================
        # Description
        # ==========================

        description = QLabel(
            "This module contains Excel automation tools."
        )

        description.setStyleSheet("""
            font-size:15px;
            color:gray;
        """)

        scroll_layout.addWidget(title)
        scroll_layout.addWidget(description)

        scroll_layout.addSpacing(20)

        # ==========================
        # Section Title
        # ==========================

        section = QLabel("Available Tools")
        section.setStyleSheet("""
            font-size:20px;
            font-weight:bold;
        """)

        scroll_layout.addWidget(section)

        merge_card = FeatureCard(
            "📑",
            "Merge Workbook",
            "Merge multiple Excel files into one workbook."
        )

        merge_card.clicked.connect(
            self.open_merge_requested.emit
        )

        scroll_layout.addWidget(merge_card)

        duplicate_card = FeatureCard(
            "🧹",
            "Remove Duplicate",
            "Remove duplicate rows from your workbook."
        )

        duplicate_card.clicked.connect(
            self.open_duplicate_requested.emit
        )

        scroll_layout.addWidget(duplicate_card)

        split_card = FeatureCard(
            "✂️",
            "Split Data",
            "Split workbook into multiple files."
        )

        split_card.clicked.connect(
            self.open_split_requested.emit
        )

        scroll_layout.addWidget(split_card)

        summary_card = FeatureCard(
            "📊",
            "Summary Report",
            "Generate workbook statistics."
        )

        summary_card.clicked.connect(
            self.open_summary_requested.emit
        )

        scroll_layout.addWidget(summary_card)

        scroll_layout.addStretch()

        # ==================================
        # Finish Scroll Area
        # ==================================

        scroll_widget.setLayout(scroll_layout)

        scroll.setWidget(scroll_widget)

        layout.addWidget(scroll)

        self.setLayout(layout)