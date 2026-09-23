from PySide6.QtCore import QAbstractListModel, QModelIndex, Qt
from PySide6.QtGui import QIcon


class CustomItemModel(QAbstractListModel):
    ObjectRole = Qt.ItemDataRole.UserRole + 1

    def __init__(self, items=None, parent=None):
        super().__init__(parent)
        self._items = items if items is not None else []

    def rowCount(self, parent=QModelIndex()) -> int:
        if parent.isValid():
            return 0
        return len(self._items)

    def data(self, index: QModelIndex, role: int = Qt.ItemDataRole.DisplayRole):
        if not index.isValid() or not (0 <= index.row() < len(self._items)):
            return None

        item = self._items[index.row()]

        if role == Qt.ItemDataRole.DisplayRole:
            return item.get("name", "")

        if role == Qt.ItemDataRole.EditRole:
            return item.get("name", "")

        if role == Qt.ItemDataRole.ToolTipRole:
            return item.get("tooltip", f"Details for {item.get('name')}")

        if role == Qt.ItemDataRole.DecorationRole:
            icon_path = item.get("icon")
            return QIcon(icon_path) if icon_path else None

        if role == self.ObjectRole:
            return item

        return None


    def flags(self, index: QModelIndex) -> Qt.ItemFlag:
        default_flags = super().flags(index)
        if index.isValid():

            return (
                default_flags
                | Qt.ItemFlag.ItemIsEditable
                | Qt.ItemFlag.ItemIsEnabled
                | Qt.ItemFlag.ItemIsSelectable
            )
        return default_flags

    def setData(
        self, index: QModelIndex, value, role: int = Qt.ItemDataRole.EditRole
    ) -> bool:
        if not index.isValid() or role != Qt.ItemDataRole.EditRole:
            return False

        row = index.row()
        text = str(value).strip()
        if text and self._items[row]["name"] != text:
            self._items[row]["name"] = text
            self.dataChanged.emit(index, index, [Qt.ItemDataRole.DisplayRole])
            return True
        return False

    def add_item(self, item: dict):
        new_row = len(self._items)
        self.beginInsertRows(QModelIndex(), new_row, new_row)
        self._items.append(item)
        self.endInsertRows()

    def remove_item(self, row: int):
        if not (0 <= row < len(self._items)):
            return
        self.beginRemoveRows(QModelIndex(), row, row)
        del self._items[row]
        self.endRemoveRows()

    def clear(self):
        self.beginResetModel()
        self._items.clear()
        self.endResetModel()