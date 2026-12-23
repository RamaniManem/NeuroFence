
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel
)
from PyQt6.QtCore import Qt


class ScanSummary(QWidget):
    """Displays a summary of forensic scan findings."""

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setMinimumWidth(400)

        self.total_label = QLabel("Total Findings: 0")
        self.high_label = QLabel("High Severity: 0")
        self.medium_label = QLabel("Medium Severity: 0")
        self.low_label = QLabel("Low Severity: 0")
        self.status_label = QLabel("Scan Status: Waiting")

        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)

        title = QLabel("Forensic Scan Summary")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title.setStyleSheet(
            "font-size: 20px; font-weight: bold; color: #38BDF8;"
        )

        for label in (
            self.total_label,
            self.high_label,
            self.medium_label,
            self.low_label,
            self.status_label
        ):
            label.setStyleSheet(
                "color: #E2E8F0; padding: 10px; "
                "background-color: #1E293B; border-radius: 5px;"
            )

        layout.addWidget(title)
        layout.addWidget(self.total_label)
        layout.addWidget(self.high_label)
        layout.addWidget(self.medium_label)
        layout.addWidget(self.low_label)
        layout.addWidget(self.status_label)

    def update_summary(self, findings, status="Completed"):
        high = sum(
            1 for item in findings
            if str(item.get("severity", "")).lower() == "high"
        )
        medium = sum(
            1 for item in findings
            if str(item.get("severity", "")).lower() == "medium"
        )
        low = sum(
            1 for item in findings
            if str(item.get("severity", "")).lower() == "low"
        )

        self.total_label.setText(f"Total Findings: {len(findings)}")
        self.high_label.setText(f"High Severity: {high}")
        self.medium_label.setText(f"Medium Severity: {medium}")
        self.low_label.setText(f"Low Severity: {low}")
        self.status_label.setText(f"Scan Status: {status}")
