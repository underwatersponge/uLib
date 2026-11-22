import json
import hou

try:
    from PySide6 import QtCore,QtGui,QtWidgets
except ImportError:
    from PySide2 import QtCore,QtGui,QtWidgets

from .CategoryPanel import CategoryPanel
from .Viewport import Viewport
from .InfoView import InfoView

class MainWindow(QtWidgets.QWidget):
    def __init__(self, parent = None):
        super().__init__(parent)
        self.setWindowTitle("Test Window")

        hbox = QtWidgets.QHBoxLayout()

        categoryPanel = CategoryPanel()
        hbox.addWidget(categoryPanel)
        hbox.addStretch()

        viewport = Viewport()
        hbox.addWidget(viewport)
        hbox.addStretch()

        infoView = InfoView()
        hbox.addWidget(infoView)
        
        self.setLayout(hbox)

    def Show(self):
        self.show()