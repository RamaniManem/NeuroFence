
import sys

from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
)
from PyQt6.QtCore import Qt


class NeuroFenceWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("NeuroFence | AI Model Forensics")
        self.setMinimumSize(950, 600)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #0b1120;
            }

            QLabel {
                color: #e2e8f0;
            }

            QFrame#panel {
                background-color: #172033;
                border: 1px solid #263449;
                border-radius: 12px;
            }

            QPushButton {
                background-color: #2563eb;
                color: white;
                border: none;
                border-radius: 7px;
                padding: 11px 20px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #1d4ed8;
            }
        """)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(35, 30, 35, 30)
        main_layout.setSpacing(22)

        # Header
        title = QLabel("NeuroFence")
        title.setStyleSheet(
            "font-size: 30px; font-weight: bold; color: #60a5fa;"
        )

        subtitle = QLabel(
            "LLM Weight Poisoning & Backdoor Scanner"
        )
        subtitle.setStyleSheet(
            "font-size: 14px; color: #94a3b8;"
        )

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        # Model panel
        model_panel = QFrame()
        model_panel.setObjectName("panel")

        model_layout = QVBoxLayout(model_panel)
        model_layout.setContentsMargins(22, 22, 22, 22)

        model_heading = QLabel("MODEL SELECTION")
        model_heading.setStyleSheet(
            "font-size: 16px; font-weight: bold;"
        )

        model_info = QLabel(
            "No local model selected.\n"
            "Choose an authorized local model to begin inspection."
        )
        model_info.setStyleSheet(
            "font-size: 13px; color: #94a3b8;"
        )

        model_layout.addWidget(model_heading)
        model_layout.addWidget(model_info)

        main_layout.addWidget(model_panel)

        # Scan panel
        scan_panel = QFrame()
        scan_panel.setObjectName("panel")

        scan_layout = QVBoxLayout(scan_panel)
        scan_layout.setContentsMargins(22, 22, 22, 22)

        scan_heading = QLabel("FORENSIC SCAN STATUS")
        scan_heading.setStyleSheet(
            "font-size: 16px; font-weight: bold;"
        )

        self.status_label = QLabel("Status: Waiting for model selection")
        self.status_label.setStyleSheet(
            "font-size: 14px; color: #fbbf24;"
        )

        scan_layout.addWidget(scan_heading)
        scan_layout.addWidget(self.status_label)

        main_layout.addWidget(scan_panel)

        # Action buttons
        button_layout = QHBoxLayout()

        self.select_button = QPushButton("Select Local Model")
        self.select_button.clicked.connect(self.select_model)

        self.scan_button = QPushButton("Start Forensic Scan")
        self.scan_button.setEnabled(False)

        button_layout.addWidget(self.select_button)
        button_layout.addWidget(self.scan_button)

        main_layout.addLayout(button_layout)

        footer = QLabel(
            "NeuroFence | Defensive AI Security Research"
        )
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer.setStyleSheet("color: #64748b; font-size: 11px;")

        main_layout.addStretch()
        main_layout.addWidget(footer)

    def select_model(self):
        self.status_label.setText(
            "Status: Model selection will be connected next."
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = NeuroFenceWindow()
    window.show()

    sys.exit(app.exec())
