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
        # self.area = QtGui.QPixmap(300,200)
        # self.area.fill(QtGui.QColor("green"))
 
        # painter = QtGui.QPainter(self.area)
        # painter.drawText(QtCore.QRect(40,20,200,200), QtCore.Qt.AlignmentFlag.AlignTop | QtCore.Qt.TextFlag.TextWordWrap,"this is a placeholder text,\n nothing in here now")
        # painter.end()

        # self.label = QLabel()
        # self.label.setPixmap(self.area)
        # layout.addWidget(self.label)
        
        self.nodeGraphViewList = NodeGraphViewList()
        layout.addWidget(self.nodeGraphViewList)