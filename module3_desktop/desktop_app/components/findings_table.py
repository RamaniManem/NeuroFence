
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
)
from PyQt6.QtCore import Qt


class FindingsTable(QWidget):
    """Reusable table for displaying forensic scan findings."""

    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout(self)

        self.heading = QLabel("FORENSIC FINDINGS")
        self.heading.setStyleSheet(
            "font-size: 16px; font-weight: bold; color: #e2e8f0;"
        )

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels([
            "Category",
            "Description",
            "Severity",
            "Status",
        ])

        self.table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.table.setAlternatingRowColors(True)
        self.table.setMinimumHeight(220)

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #172033;
                color: #e2e8f0;
                gridline-color: #263449;
                border: 1px solid #263449;
                border-radius: 8px;
            }

            QHeaderView::section {
                background-color: #1e293b;
                color: #60a5fa;
                padding: 9px;
                border: none;
                font-weight: bold;
            }

            QTableWidget::item {
                padding: 7px;
            }
        """)

        layout.addWidget(self.heading)
        layout.addWidget(self.table)

    def add_finding(
        self,
        category,
        description,
        severity,
        status="Detected",
    ):
        """Add one finding to the table."""

        values = [
            category,
            description,
            severity,
            status,
        ]

        row = self.table.rowCount()
        self.table.insertRow(row)

        for column, value in enumerate(values):
            item = QTableWidgetItem(str(value))
            item.setTextAlignment(
                Qt.AlignmentFlag.AlignVCenter
                | Qt.AlignmentFlag.AlignLeft
            )

            self.table.setItem(row, column, item)

        severity_colors = {
            "low": "#86efac",
            "medium": "#fbbf24",
            "high": "#fb923c",
            "critical": "#f87171",
        }

        color = severity_colors.get(
            str(severity).lower(),
            "#e2e8f0",
        )

        self.table.item(row, 2).setForeground(
            Qt.GlobalColor.white
            if color == "#e2e8f0"
            else self.table.item(row, 2).foreground()
        )

        self.table.item(row, 2).setForeground(
            __import__(
                "PyQt6.QtGui", fromlist=["QColor"]
            ).QColor(color)
        )

    def load_findings(self, findings):
        """Load multiple findings into the table."""

        if not isinstance(findings, list):
            raise ValueError("Findings must be provided as a list.")

        self.clear_findings()

        for finding in findings:
            if not isinstance(finding, dict):
                raise ValueError("Each finding must be a dictionary.")

            self.add_finding(
                category=finding.get("category", "Unknown"),
                description=finding.get("description", ""),
                severity=finding.get("severity", "Unknown"),
                status=finding.get("status", "Detected"),
            )

    def clear_findings(self):
        """Remove all displayed findings."""

        self.table.setRowCount(0)

    def get_finding_count(self):
        """Return the number of displayed findings."""

        return self.table.rowCount()
