import os

from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QLabel,
    QMainWindow,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QSizePolicy,
    QSpacerItem,
    QVBoxLayout,
    QWidget,
)

from jetto_desktop import config
from jetto_desktop.views.hierarchy_view import HierarchyView


class MainView(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(config.APP_NAME)
        self.resize(800, 600)

        self.latest_update_info = None

        self._create_menu_bar()

        self.dock = HierarchyView(self)
        self.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, self.dock)

    def _create_menu_bar(self):
        menubar = self.menuBar()
        help_menu = menubar.addMenu('&Help')

        about_action = QAction('&About', self)
        about_action.triggered.connect(self.on_about)
        help_menu.addAction(about_action)

    def on_about(self):
        dialog = QDialog(self)
        dialog.setWindowTitle(f'About {config.APP_NAME}')
        dialog.setFixedSize(400, 200)

        layout = QVBoxLayout(dialog)

        label = QLabel(
            f'<b>{config.APP_NAME}</b><br>'
            f'Version {config.APP_VERSION}<br>'
            f'Maintained by <a href="{config.MAINTAINER_WEB}">{config.MAINTAINER}</a>'
        )
        label.setTextFormat(Qt.TextFormat.RichText)
        label.setOpenExternalLinks(True)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)

        button_close = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
        button_close.rejected.connect(dialog.close)
        layout.addWidget(button_close)

        dialog.exec()
