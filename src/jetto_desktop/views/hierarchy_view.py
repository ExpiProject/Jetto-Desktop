import os

from PySide6.QtCore import QSize, Qt, QThread, Signal
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtMultimedia import QVideoFrameFormat
from PySide6.QtWidgets import (
    QButtonGroup,
    QDialog,
    QDialogButtonBox,
    QDockWidget,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QSizePolicy,
    QSpacerItem,
    QTreeWidget,
    QVBoxLayout,
    QWidget,
)

from jetto_desktop import config


class HierarchyView(QDockWidget):
    item_submitted = Signal(str)

    def __init__(self, parent=None):
        super().__init__("Hierarchy", parent)

        self.setAllowedAreas(Qt.DockWidgetArea.LeftDockWidgetArea | Qt.DockWidgetArea.RightDockWidgetArea)

        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(8)

        top_bar = QHBoxLayout()
        top_bar.setContentsMargins(0, 0, 0, 0)
        top_bar.setSpacing(6)

        segment_frame = QFrame()
        segment_frame.setObjectName("segment_frame")
        segment_layout = QHBoxLayout(segment_frame)
        segment_layout.setContentsMargins(0, 0, 0, 0)
        segment_layout.setSpacing(0)

        self.btn_group = QButtonGroup(self)
        self.btn_group.setExclusive(True)

        self.btn_assets = QPushButton("Assets")
        self.btn_assets.setCheckable(True)
        self.btn_assets.setChecked(True)
        self.btn_assets.setProperty("position", "left")

        self.btn_shots = QPushButton("Shots")
        self.btn_shots.setCheckable(True)
        self.btn_shots.setProperty("position", "right")

        self.btn_group.addButton(self.btn_assets, 0)
        self.btn_group.addButton(self.btn_shots, 1)

        segment_layout.addWidget(self.btn_assets)
        segment_layout.addWidget(self.btn_shots)

        top_bar.addWidget(segment_frame)
        
        layout.addLayout(top_bar)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search...")
        self.search_input.textChanged.connect(self._filter_items)
        layout.addWidget(self.search_input)
        
        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)
        self.tree.setIconSize(QSize(70, 48))
        self.tree.setIndentation(14)
        layout.addWidget(self.tree)

        self.setWidget(container)

    def _filter_items(self, text: str):
        search_term = text.lower()
        for i in range(self.tree.topLevelItemCount()):
            seq_item = self.tree.topLevelItem(i)
            seq_match = search_term in seq_item.text(0).lower()
            child_matched = False

            for j in range(seq_item.childCount()):
                child = seq_item.child(j)
                matches = search_term in child.text(0).lower()
                child.setHidden(not matches and not seq_match)
                if matches:
                    child_matched = True

            seq_item.setHidden(not (seq_match or child_matched))
            if search_term and child_matched:
                seq_item.setExpanded(True)