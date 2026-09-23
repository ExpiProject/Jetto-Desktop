from PySide6.QtCore import QAbstractListModel, QModelIndex, QRect, QSize, Qt
from PySide6.QtGui import QColor, QFont, QIcon, QPainter, QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QListView,
    QMainWindow,
    QStyle,
    QStyledItemDelegate,
)

class VersionItemDelegate(QStyledItemDelegate):
    ROW_HEIGHT = 74
    THUMB_WIDTH = 110
    THUMB_HEIGHT = 62
    PADDING = 6

    def sizeHint(self, option, index):
        return QSize(option.rect.width(), self.ROW_HEIGHT)

    def paint(self, painter: QPainter, option, index):
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        rect = option.rect
        item = index.data(Qt.ItemDataRole.UserRole)
        if not item:
            painter.restore()
            return

        # Background & Selection Highlight
        is_selected = option.state & QStyle.StateFlag.State_Selected
        is_hovered = option.state & QStyle.StateFlag.State_MouseOver

        # if is_selected:
        #     bg_color = QColor("#2b3648")
        # elif is_hovered:
        #     bg_color = QColor("#242424")
        # else:
        #     bg_color = QColor("#181818")

        # painter.fillRect(rect, bg_color)

        painter.setPen(QColor("#2c2c2c"))
        painter.drawLine(rect.bottomLeft(), rect.bottomRight())

        if is_selected:
            painter.fillRect(
                QRect(rect.left(), rect.top(), 3, rect.height()),
                QColor("#3a86ff"),
            )

        # Thumbnail / Preview (Left)
        thumb_rect = QRect(
            rect.left() + 8,
            rect.top() + (self.ROW_HEIGHT - self.THUMB_HEIGHT) // 2,
            self.THUMB_WIDTH,
            self.THUMB_HEIGHT,
        )

        painter.fillRect(thumb_rect, QColor("#101010"))
        painter.setPen(QColor("#333333"))
        painter.drawRect(thumb_rect)

        pixmap = item.get("pixmap")
        if pixmap and not pixmap.isNull():
            scaled = pixmap.scaled(
                thumb_rect.size(),
                Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                Qt.TransformationMode.SmoothTransformation,
            )
            painter.setClipRect(thumb_rect)
            dx = (scaled.width() - thumb_rect.width()) // 2
            dy = (scaled.height() - thumb_rect.height()) // 2
            painter.drawPixmap(thumb_rect.topLeft() - QRect(dx, dy, 0, 0).topLeft(), scaled)
            painter.setClipping(False)

        # Middle Section: Version Title & App Name
        text_x = thumb_rect.right() + 14

        font_title = QFont()
        font_title.setBold(True)
        font_title.setPointSize(10)
        painter.setFont(font_title)
        # painter.setPen(QColor("#ffffff"))
        painter.drawText(
            QRect(text_x, rect.top() + 14, 250, 20),
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
            item.get("version", ""),
        )

        font_sub = QFont()
        font_sub.setPointSize(9)
        painter.setFont(font_sub)
        painter.setPen(QColor("#ff9800"))
        app_text = f"{item.get('app', 'Blender')}"
        painter.drawText(
            QRect(text_x, rect.top() + 38, 250, 20),
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
            app_text,
        )

        # Right Section: User & Date / File Size
        meta_rect_width = 240
        meta_right = rect.right() - 14
        meta_left = meta_right - meta_rect_width

        painter.setFont(font_sub)
        painter.setPen(QColor("#8ea2b8"))
        painter.drawText(
            QRect(meta_left, rect.top() + 14, meta_rect_width, 20),
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter,
            f"{item.get('user', '')}",
        )

        meta_str = f"{item.get('date', '')}  -  {item.get('size', '')}"
        painter.setPen(QColor("#6b7582"))
        painter.drawText(
            QRect(meta_left, rect.top() + 38, meta_rect_width, 20),
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter,
            meta_str,
        )

        painter.restore()


class VersionModel(QAbstractListModel):
    def __init__(self, items=None, parent=None):
        super().__init__(parent)
        self._items = items or []

    def rowCount(self, parent=QModelIndex()):
        return 0 if parent.isValid() else len(self._items)

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid() or not (0 <= index.row() < len(self._items)):
            return None

        if role == Qt.ItemDataRole.UserRole:
            return self._items[index.row()]

        return None