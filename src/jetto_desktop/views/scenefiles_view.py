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
    QSplitter,
    QTableView,
    QTableWidget,
    QTableWidgetItem,
    QTreeWidget,
    QVBoxLayout,
    QWidget,
)

from jetto_desktop.views.components.custom_list_model import CustomItemModel
from jetto_desktop.views.components.file_list_model import (
    VersionItemDelegate,
    VersionModel,
)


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
        dummy_data_3 = [
            {
                "version": "v0002",
                "app": "Blender",
                "user": "iyapi",
                "date": "15.09.26, 13:52:54",
                "size": "1.09 mb",
                "pixmap": None,  # Pass a QPixmap here for actual screenshots
            },
            {
                "version": "v0001",
                "app": "Blender",
                "user": "iyapi",
                "date": "15.09.26, 13:49:53",
                "size": "0.77 mb",
                "pixmap": None,
            },
        ]

        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(8)
        main_splitter = QSplitter(Qt.Orientation.Horizontal)
        layout.addWidget(main_splitter)

        left_splitter = QSplitter(Qt.Orientation.Vertical)

        dept_container = QWidget()
        dept_layout = QVBoxLayout(dept_container)
        dept_layout.setContentsMargins(0, 0, 0, 0)
        dept_layout.setSpacing(4)
        
        dept_label = QLabel("Departments")
        
        deparment_model = CustomItemModel(dummy_data)
        deparment_view = QListView()
        deparment_view.setModel(deparment_model)

        deparment_view.setUniformItemSizes(True)
        deparment_view.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

        dept_layout.addWidget(dept_label)
        dept_layout.addWidget(deparment_view)

        task_container = QWidget()
        task_layout = QVBoxLayout(task_container)
        task_layout.setContentsMargins(0, 4, 0, 0)
        task_layout.setSpacing(4)

        task_label = QLabel("Tasks")
        
        task_model = CustomItemModel(dummy_data_2)
        task_view = QListView()
        task_view.setModel(task_model)
        
        task_view.setUniformItemSizes(True)
        task_view.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

        task_layout.addWidget(task_label)
        task_layout.addWidget(task_view)

        left_splitter.addWidget(dept_container)
        left_splitter.addWidget(task_container)
        left_splitter.setSizes([300, 300])

        right_widget = QWidget()
        files_layout = QVBoxLayout(right_widget)
        files_layout.setContentsMargins(8, 0, 0, 0)
        files_layout.setSpacing(8)

        files_label = QLabel("Files")
        files_view = QListView()
        model = VersionModel(dummy_data_3, parent=self)
        delegate = VersionItemDelegate(files_view)

        files_view.setModel(model)
        files_view.setItemDelegate(delegate)

        files_view.setUniformItemSizes(True)
        files_view.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        files_view.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        files_layout.addWidget(files_label)
        files_layout.addWidget(files_view)

        main_splitter.addWidget(left_splitter)
        main_splitter.addWidget(right_widget)

        main_splitter.setStretchFactor(0, 1)
        main_splitter.setStretchFactor(1, 2)
        main_splitter.setSizes([300, 600])
