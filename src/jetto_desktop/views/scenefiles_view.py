from PySide6.QtCore import QSize, Qt, QThread, Signal
from PySide6.QtGui import QAction, QKeySequence, QPixmap
from PySide6.QtMultimedia import QVideoFrameFormat
from PySide6.QtWidgets import (
    QAbstractItemView,
    QButtonGroup,
    QDialog,
    QDialogButtonBox,
    QDockWidget,
    QFrame,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QListView,
    QMainWindow,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QSizePolicy,
    QSpacerItem,
    QTableView,
    QTableWidget,
    QTableWidgetItem,
    QTreeWidget,
    QVBoxLayout,
    QWidget,
)

from jetto_desktop.views.components.custom_list_model import CustomItemModel


class SceneFilesView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        dummy_data = [
            {"name": "Layout", "tooltip": "Layout"},
            {"name": "Animation", "tooltip": "Animation"},
            {"name": "FX", "tooltip": "FX"},
            {"name": "Lighting", "tooltip": "Lighting"},
            {"name": "Compositing", "tooltip": "Compositing"},
        ]
        dummy_data_2 = [
            {"name": "Layout", "tooltip": "Layout"},
        ]

        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(8)

        pick_layout = QVBoxLayout()
        pick_layout.setContentsMargins(8, 8, 8, 8)
        pick_layout.setSpacing(8)

        deparment_model = CustomItemModel(dummy_data)
        deparment_view = QListView()
        deparment_view.setModel(deparment_model)

        deparment_view.setUniformItemSizes(True)
        deparment_view.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        
        task_model = CustomItemModel(dummy_data_2)
        task_view = QListView()
        task_view.setModel(task_model)
        
        task_view.setUniformItemSizes(True)
        task_view.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

        pick_layout.addWidget(deparment_view)
        pick_layout.addWidget(task_view)
        
        layout.addLayout(pick_layout)


