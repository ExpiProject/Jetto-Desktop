from PySide6.QtCore import QAbstractTableModel, QModelIndex, Qt


class TwoColumnModel(QAbstractTableModel):

    def __init__(self, data, headers=None):
        super().__init__()
        # Expecting a list of pairs: [("Key1", "Val1"), ("Key2", "Val2")]
        self._data = data
        self._headers = headers or ["Property", "Value"]

    def rowCount(self, parent=QModelIndex()):
        return len(self._data)

    def columnCount(self, parent=QModelIndex()):
        return 2

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None

        if role == Qt.ItemDataRole.DisplayRole:
            row = index.row()
            col = index.column()
            return str(self._data[row][col])

        return None

    def headerData(
        self, section, orientation, role=Qt.ItemDataRole.DisplayRole
    ):
        if (
            orientation == Qt.Orientation.Horizontal
            and role == Qt.ItemDataRole.DisplayRole
        ):
            return self._headers[section]
        return super().headerData(section, orientation, role)