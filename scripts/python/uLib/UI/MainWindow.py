import json
import hou

try:
    from PySide6 import QtCore,QtGui,QtWidgets
except ImportError:
    from PySide2 import QtCore,QtGui,QtWidgets

from .CategoryPanel import CategoryPanel
from .Viewport import Viewport
from .InfoView import InfoView
from ..Interaction.DragFilter import DragFilter

class MainWindow(QtWidgets.QWidget):
    def __init__(self, parent = None):
        super().__init__(parent)
        self.setWindowTitle("Test Window")

        self.dragfilter = DragFilter()
        QtWidgets.QApplication.instance().installEventFilter(self.dragfilter)

        self.vLayout = QtWidgets.QVBoxLayout()

        self.splitter = QtWidgets.QSplitter(QtCore.Qt.Orientation.Horizontal)
        self.splitter.setChildrenCollapsible(False)
        self.splitter.setHandleWidth(6)
        self.splitter.setSizes([100,200,100])
        self.setStyleSheet("""
            QSplitter::handle{
                background-color: #ff0000;
                border:1px solid #00ff00;
            }
            """
            )

        categoryPanel = CategoryPanel()
        self.splitter.addWidget(categoryPanel)
        viewport = Viewport()
        self.splitter.addWidget(viewport)
        infoView = InfoView()
        self.splitter.addWidget(infoView)

        self.vLayout.addWidget(self.splitter)
        self.setLayout(self.vLayout)

    def Show(self):
        self.show()

    """Override Functions"""
    def closeEvent(self, event):#:QtGui.QCloseEvent):
        QtWidgets.QApplication.instance().removeEventFilter(self.dragfilter)