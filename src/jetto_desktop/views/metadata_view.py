import os

from PySide6.QtCore import QSize, Qt, QThread, Signal
from PySide6.QtGui import QAction, QKeySequence, QPixmap
from PySide6.QtMultimedia import QVideoFrameFormat
from PySide6.QtWidgets import (
    QButtonGroup,
    QDialog,
    QDialogButtonBox,
    QDockWidget,
    QFrame,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QSizePolicy,
    QSpacerItem,
    QTableView,
    QTableWidgetItem,
    QTreeWidget,
    QVBoxLayout,
    QWidget,
)

from jetto_desktop import config
from jetto_desktop.views.components.two_colum_table import TwoColumnModel


class MetadataView(QDockWidget):
    item_submitted = Signal(str)

    def __init__(self, parent=None):
        super().__init__("Metadata", parent)

        dummy_data = [
            ("Description", "blablabla"),
            ("Frames", "67"),
            ("In", "101"),
            ("Out", "167"),
            ("Resolution", "2560x1080")
        ]

        self.setAllowedAreas(Qt.DockWidgetArea.LeftDockWidgetArea | Qt.DockWidgetArea.RightDockWidgetArea)

        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFrameShadow(QFrame.Shadow.Sunken)
        layout.addWidget(line)

        label_name = QLabel("Name")
        label_name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label_name.setText("Name")

        label_thumbnail = QLabel("Thumbnail")
        label_thumbnail.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pixmap = QPixmap(config.PLACEHOLDER_IMAGE)
        label_thumbnail.setPixmap(pixmap)

        layout.addWidget(label_name)
        layout.addWidget(label_thumbnail)

        model = TwoColumnModel(dummy_data, headers=["Property", "Value"])
        table_view = QTableView()
        table_view.setModel(model)
        
        header = table_view.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        table_view.verticalHeader().setVisible(False)
        table_view.setAlternatingRowColors(True)
        layout.addWidget(table_view)

        self.setWidget(container)