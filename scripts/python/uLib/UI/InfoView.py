try:
    from PySide6 import QtCore,QtGui
    from PySide6.QtWidgets import QWidget,QTreeWidgetItem,QLabel,QVBoxLayout
except ImportError:
    from PySide2 import QtCore,QtGui
    from PySide2.QtWidgets import QWidget,QTreeWidgetItem,QLabel,QVBoxLayout

class InfoView(QWidget):
    def __init__(self, parent = None):
        super().__init__(parent)

        layout = QVBoxLayout(self)
        self.label = QLabel("info view\ninfo view\ninfo view\ninfo view\n",self)
        layout.addWidget(self.label)
