try:
    from PySide6 import QtCore,QtGui
    from PySide6.QtWidgets import QWidget,QTreeWidgetItem,QLabel,QVBoxLayout,QPlainTextEdit
    from PySide6.QtGui import QPixmap
except ImportError:
    from PySide2 import QtCore,QtGui
    from PySide2.QtWidgets import QWidget,QTreeWidgetItem,QLabel,QVBoxLayout,QPlainTextEdit

from pathlib import Path

class InfoView(QWidget):
    def __init__(self, parent = None):
        super().__init__(parent)

        layout = QVBoxLayout(self)
        scriptDir = Path(__file__).resolve().parent
        imagepath = scriptDir / "VOP_bxdf_pxrsurface.png"
        pixmap = QPixmap(str(imagepath))
        self.imgLabel = QLabel()
        self.imgLabel.setPixmap(pixmap)
        layout.addWidget(self.imgLabel)

        self.nameLabel = QLabel("name")
        layout.addWidget(self.nameLabel)

        self.descWidget = QPlainTextEdit()
        self.descWidget.setFixedHeight(100)
        self.descWidget.setPlaceholderText("...")
        layout.addWidget(self.descWidget)

    def Refresh(self,name:str, workContext:str, desc:str):
        self.nameLabel.setText(name)

        scriptDir = Path(__file__).resolve().parent
        imagepath = scriptDir / "a.png"
        pixmap = QPixmap(str(imagepath))
        self.imgLabel.setPixmap(pixmap)

        self.descWidget.setPlainText(desc)