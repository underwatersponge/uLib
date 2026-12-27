try:
    from PySide6 import QtCore,QtGui
    from PySide6.QtWidgets import QWidget,QTreeWidgetItem,QLabel,QVBoxLayout
except ImportError:
    from PySide2 import QtCore,QtGui
    from PySide2.QtWidgets import QWidget,QTreeWidgetItem,QLabel,QVBoxLayout

from .NodeGraphicView import NodeGraphViewItem,NodeGraphViewList

class Viewport(QWidget):
    def __init__(self, parent = None):
        super().__init__(parent)

        layout = QVBoxLayout(self)
        
        self.nodeGraphViewList = NodeGraphViewList()
        layout.addWidget(self.nodeGraphViewList)