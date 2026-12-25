
from PyQt6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton
)
from PyQt6.QtCore import pyqtSignal


class FindingSearch(QWidget):
    """Reusable search component for forensic findings."""

    search_changed = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        layout = QHBoxLayout(self)

        title = QLabel("Search Findings:")

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Enter keyword to search..."
        )

        self.search_input.setStyleSheet("""
            QLineEdit {
                background-color: #1E293B;
                color: #E2E8F0;
                padding: 9px;
                border: 1px solid #475569;
                border-radius: 5px;
            }
        """)

        self.clear_button = QPushButton("Clear")
        self.clear_button.setStyleSheet("""
            QPushButton {
                background-color: #334155;
                color: white;
                padding: 8px 14px;
                border-radius: 5px;
            }

            QPushButton:hover {
                background-color: #475569;
            }
        """)

        self.search_input.textChanged.connect(
            self.search_changed.emit
        )

        self.clear_button.clicked.connect(
            self.clear_search
        )

        layout.addWidget(title)
        layout.addWidget(self.search_input)
        layout.addWidget(self.clear_button)

    def get_search_text(self):
        return self.search_input.text().strip()

    def clear_search(self):
        self.search_input.clear()
