
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QFileDialog,
)
from PyQt6.QtCore import pyqtSignal


class ModelSelector(QWidget):
    """Reusable component for selecting a local AI model folder."""

    model_selected = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.selected_path = None

        layout = QVBoxLayout(self)

        self.heading = QLabel("LOCAL MODEL SELECTION")
        self.heading.setStyleSheet(
            "font-size: 15px; font-weight: bold; color: #e2e8f0;"
        )

        self.path_label = QLabel("No model folder selected.")
        self.path_label.setWordWrap(True)
        self.path_label.setStyleSheet(
            "font-size: 12px; color: #94a3b8;"
        )

        self.browse_button = QPushButton("Browse Local Model")
        self.browse_button.clicked.connect(self.select_model)

        layout.addWidget(self.heading)
        layout.addWidget(self.path_label)
        layout.addWidget(self.browse_button)

    def select_model(self):
        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Local Model Folder",
        )

        if not folder:
            return

        self.selected_path = folder
        self.path_label.setText(f"Selected model folder:\n{folder}")

        self.model_selected.emit(folder)

    def get_selected_model(self):
        return self.selected_path

    def clear_selection(self):
        self.selected_path = None
        self.path_label.setText("No model folder selected.")
