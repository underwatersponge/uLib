try:
    from PySide6 import QtCore,QtGui
    from PySide6.QtCore import Signal
    from PySide6.QtWidgets import QWidget,QTreeWidgetItem,QLabel,QVBoxLayout,QListWidgetItem
except ImportError:
    from PySide2 import QtCore,QtGui
    from PySide2.QtWidgets import QWidget,QTreeWidgetItem,QLabel,QVBoxLayout,QListWidgetItem

from .NodeGraphicView import NodeGraphViewItem,NodeGraphViewList

class Viewport(QWidget):
    NGListItemChanged = Signal(QListWidgetItem)
    def __init__(self, parent = None):

        super().__init__(parent)

        layout = QVBoxLayout(self)
        
        self.nodeGraphViewList = NodeGraphViewList()
        layout.addWidget(self.nodeGraphViewList)

        self.nodeGraphViewList.itemClicked.connect(self.NGListItemChanged.emit)
        # self.nodeGraphViewList.itemDoubleClicked.connect(self.NGListItemChanged.emit)
        
    # def GetCurNGItem(self):
    #     return(self.nodeGraphViewList.CurNGItem)