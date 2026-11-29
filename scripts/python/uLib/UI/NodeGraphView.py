try:
    from PySide6 import QtCore,QtGui
    from PySide6.QtWidgets import QWidget,QTreeWidgetItem,QLabel,QVBoxLayout,QListWidget,QListWidgetItem
except ImportError:
    from PySide2 import QtCore,QtGui
    from PySide2.QtWidgets import QWidget,QTreeWidgetItem,QLabel,QVBoxLayout,QListWidget,QListWidgetItem

import hou

class NodeGraphViewItem():
    def __init__(self):
        self.testText ="hello"

class NodeGraphViewList(QListWidget):
    def __init__(self, parent = None):
        super().__init__(parent)
        self.setDragEnabled(True)
        for item in ["first", "second", "three"]:
            item = QListWidgetItem(item)
            item.setData(QtCore.Qt.ItemDataRole.UserRole,{"label":"Label", "id":37})
            self.addItem(item)

        self.itemClicked.connect(self.OnClicked)
        self.itemDoubleClicked.connect(self.OnDoubleClicked)

    def OnClicked(self, item):#item:QListWidgetItem):
        data = item.data(QtCore.Qt.ItemDataRole.UserRole)
        print(data)
    def OnDoubleClicked(self,item):
        data = item.data(QtCore.Qt.ItemDataRole.UserRole)
        print("double clicked")


    """Override Functions"""
    def startDrag(self, supportedActions):#override function
        item = self.currentItem()
        data = item.data(QtCore.Qt.ItemDataRole.UserRole)
        print(data)
        print("draginig!")

        mimeData = QtCore.QMimeData()

        drag = QtGui.QDrag(self)
        drag.setMimeData(mimeData)
        test = drag.exec_(QtCore.Qt.DropAction.CopyAction)
        print(test)
        
    def dragEnterEvent(self, event):
        print("drag enter event")
        print(event)
    def dragLeaveEvenet(self, event):
        print("drag leave event")
        print(event)
    def dragMoveEvent(self, event):
        print("drag move event")
        print(event)
    def dragEvent(self, event):
        print("drag event")
        print(event)