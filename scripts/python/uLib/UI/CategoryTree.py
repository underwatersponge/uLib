
try:
    from PySide6 import QtCore
    from PySide6.QtWidgets import QTreeWidget,QTreeWidgetItem
except ImportError:
    from PySide2 import QtCore
    from PySide2.QtWidgets import QTreeWidget,QTreeWidgetItem

class CategoryTree(QTreeWidget):
    def AddItem(self, parent, text, data:str|None, count:int|None = None) ->QTreeWidgetItem:
        item = QTreeWidgetItem(parent, [text])
        item.setData(0, QtCore.Qt.ItemDataRole.UserRole, data)
        item.setData(0, QtCore.Qt.ItemDataRole.UserRole + 1, count)
        # self.addTopLevelItem(item)

        return item
