try:
    from PySide6 import QtCore
    from PySide6.QtWidgets import QDialog,QFormLayout,QLineEdit,QPlainTextEdit,QDialogButtonBox
except ImportError:
    from PySide2 import QtCore
    from PySide2.QtWidgets import QDialog,QFormLayout,QLineEdit,QPlainTextEdit,QDialogButtonBox

from dataclasses import dataclass,field    

@dataclass
class NodeGraphicInfo:
    name:str="noName"
    desc:str="noDesc"

class NodeGraphicInfoEditorUI(QDialog):
    def __init__(self, parent = None):
        super().__init__(parent)
        self.setWindowTitle("NodeGraphicInfo")
        self.setWindowFlags(self.windowFlags() | QtCore.Qt.WindowType.Tool)
        self.resize(300,200)

        form = QFormLayout(self)

        self.nameEditor =  QLineEdit()
        self.descEditor = QLineEdit()
        self.btn = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        self.btn.accepted.connect(self.accept)
        self.btn.rejected.connect(self.reject)

        form.addRow("Name:", self.nameEditor)
        form.addRow("Desc:", self.descEditor)
        form.addRow(self.btn)

    def GetData(self) ->NodeGraphicInfo:
        dataInfo = NodeGraphicInfo()
        if self.nameEditor.text():
            dataInfo.name = self.nameEditor.text()
        if self.descEditor.text():
            dataInfo.desc = self.descEditor.text()

        return dataInfo
