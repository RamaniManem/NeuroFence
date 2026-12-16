
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QProgressBar,
    QFrame,
)
from PyQt6.QtCore import Qt


class ScanStatusWidget(QWidget):
    """Reusable widget for displaying forensic scan status."""

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("scanStatusWidget")

        self.setStyleSheet("""
            QFrame#statusPanel {
                background-color: #172033;
                border: 1px solid #263449;
                border-radius: 12px;
            }

            QLabel {
                color: #e2e8f0;
            }

            QProgressBar {
                background-color: #263449;
                border: none;
                border-radius: 5px;
                height: 10px;
                text-align: center;
            }

            QProgressBar::chunk {
                background-color: #2563eb;
                border-radius: 5px;
            }
        """)

        panel = QFrame()
        panel.setObjectName("statusPanel")

        layout = QVBoxLayout(panel)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(12)

        self.heading = QLabel("FORENSIC SCAN STATUS")
        self.heading.setStyleSheet(
            "font-size: 15px; font-weight: bold;"
        )

        self.status_label = QLabel("Status: Ready")
        self.status_label.setStyleSheet(
            "font-size: 14px; color: #fbbf24;"
        )

        self.details_label = QLabel(
            "Waiting for a forensic scan to begin."
        )
        self.details_label.setWordWrap(True)
        self.details_label.setStyleSheet(
            "font-size: 12px; color: #94a3b8;"
        )

        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(False)

        layout.addWidget(self.heading)
        layout.addWidget(self.status_label)
        layout.addWidget(self.details_label)
        layout.addWidget(self.progress_bar)

        main_layout = QVBoxLayout(self)
        main_layout.addWidget(panel)

    def set_ready(self, message="Waiting for scan to begin."):
        self._update_status(
            "Ready",
            message,
            "#fbbf24",
            0,
        )

    def set_scanning(self, progress=0):
        progress = max(0, min(100, int(progress)))

        self._update_status(
            "Scanning",
            "Forensic analysis is in progress.",
            "#60a5fa",
            progress,
        )

    def set_completed(self, message="Forensic scan completed."):
        self._update_status(
            "Completed",
            message,
            "#86efac",
            100,
        )

    def set_failed(self, message="An error occurred during scanning."):
        self._update_status(
            "Failed",
            message,
            "#f87171",
            0,
        )

    def _update_status(self, status, message, color, progress):
        self.status_label.setText(f"Status: {status}")
        self.status_label.setStyleSheet(
            f"font-size: 14px; color: {color};"
        )
        self.details_label.setText(message)
        self.progress_bar.setValue(progress)
