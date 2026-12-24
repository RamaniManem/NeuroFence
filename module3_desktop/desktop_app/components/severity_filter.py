
from PyQt6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QLabel,
    QComboBox
)
from PyQt6.QtCore import pyqtSignal

class SeverityFilter(QWidget):
    """Reusable severity filter for forensic findings."""

    severity_changed = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setup_ui()

    def setup_ui(self):
        layout = QHBoxLayout(self)

        title = QLabel("Filter by Severity:")

        self.severity_combo = QComboBox()
        self.severity_combo.addItems([
            "All",
            "High",
            "Medium",
            "Low"
        ])

        self.severity_combo.currentTextChanged.connect(
            self.on_severity_changed
        )

        self.severity_combo.setStyleSheet("""
            QComboBox {
                background-color: #1E293B;
                color: #E2E8F0;
                padding: 8px;
                border: 1px solid #475569;
                border-radius: 5px;
                min-width: 120px;
            }

            QComboBox QAbstractItemView {
                background-color: #1E293B;
                color: #E2E8F0;
                selection-background-color: #2563EB;
            }
        """)

        title.setStyleSheet("""
            QLabel {
                color: #E2E8F0;
                font-size: 14px;
                font-weight: bold;
            }
        """)

        layout.addWidget(title)
        layout.addWidget(self.severity_combo)
        layout.addStretch()

    def on_severity_changed(self, severity):
        self.severity_changed.emit(severity)

    def get_selected_severity(self):
        return self.severity_combo.currentText()

    def reset_filter(self):
        self.severity_combo.setCurrentText("All")