try:
    from PySide6 import QtCore,QtGui
    from PySide6.QtWidgets import QWidget,QTreeWidgetItem,QLabel,QVBoxLayout,QListWidget,QListWidgetItem,QListView
except ImportError:
    from PySide2 import QtCore,QtGui
    from PySide2.QtWidgets import QWidget,QTreeWidgetItem,QLabel,QVBoxLayout,QListWidget,QListWidgetItem,QListView

from pathlib import Path
import hou

from ..Interaction.Serialization import Serialization
from .NodeGraphicInfoEditor import NodeGraphicInfoEditorUI,NodeGraphicInfo

class NodeGraphViewItem():
    def __init__(self):
        self.testText ="hello"

class NodeGraphViewList(QListWidget):
    def __init__(self, parent = None):
        super().__init__(parent)
        self.setDragEnabled(True)
        self.setViewMode(QListView.ViewMode.IconMode)
        self.setResizeMode(QListView.ResizeMode.Adjust)
        for item in ["first", "second", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twenteen"]:
            item = QListWidgetItem(item)

            scriptDir = Path(__file__).resolve().parent
            imagepath = scriptDir / "VOP_bxdf_pxrsurface.png"
            item.setIcon(QtGui.QIcon(str(imagepath)))
            item.setData(QtCore.Qt.ItemDataRole.UserRole,{"label":"Label", "id":37})
            self.addItem(item)

        self.itemClicked.connect(self.OnClicked)
        self.itemDoubleClicked.connect(self.OnDoubleClicked)

        self.addBlock = False

    def OnClicked(self, item:QListWidgetItem) ->None:
        data = item.data(QtCore.Qt.ItemDataRole.UserRole)
        print(data)

    def OnDoubleClicked(self,item:QListWidgetItem) ->None:
        data = item.data(QtCore.Qt.ItemDataRole.UserRole)
        print("double clicked")

    def AddItem(self, name:str = "hello") ->None:
        # find a better way to implement that? a timer?
        presseL = QtGui.QGuiApplication.mouseButtons() & QtCore.Qt.MouseButton.LeftButton
        presseR = QtGui.QGuiApplication.mouseButtons() & QtCore.Qt.MouseButton.RightButton

        if not presseL:
            nodes = hou.selectedNodes()
            ngInfoEdit = NodeGraphicInfoEditorUI(parent = self)
            ngInfo = None
            if ngInfoEdit.exec():
                ngInfo = ngInfoEdit.GetData()
                print("=============={}================={}==================".format(ngInfo.name,ngInfo.desc))
            
            item = QListWidgetItem(name)
            scriptDir = Path(__file__).resolve().parent
            imagepath = scriptDir / "VOP_bxdf_pxrsurface.png"
            item.setIcon(QtGui.QIcon(str(imagepath)))   
            self.addItem(item)
            Serialization(nodes,ngInfo)
        self.addBlock = False

    """Override Functions"""
    def startDrag(self, supportedActions) ->None:
        item = self.currentItem()
        data = item.data(QtCore.Qt.ItemDataRole.UserRole)
        print(data)
        print("draginig!")

        mimeData = QtCore.QMimeData()

        drag = QtGui.QDrag(self)
        drag.setMimeData(mimeData)
        test = drag.exec_(QtCore.Qt.DropAction.CopyAction)
        print(test)
        
    def dragEnterEvent(self, event) ->None:
        if event.source() == self:
            event.ignore()
        else:
            self.addBlock = False
            print("drag enter event")
        
        # print(event)
    def dragLeaveEvenet(self, event) ->None:
        print("drag leave event")
        # print(event)
    def dragMoveEvent(self, event) ->None:
        if not self.addBlock:
            import hdefereval
            hdefereval.executeDeferred(self.AddItem)
        self.addBlock = True
          
        print("drag move event")
        # print(event)
    def dragEvent(self, event) ->None:
        if not self.addBlock:
            import hdefereval
            hdefereval.executeDeferred(self.AddItem)
        self.addBlock = True
        print("drag event")
