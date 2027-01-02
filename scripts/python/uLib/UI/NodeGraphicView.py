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
from ..Utility.Utility import *
from ..Interaction.Serialization import SerializationInfo,WorkContextEnum,GetWorkContext
from ..Interaction.Serialization import WorkContextEnum
from ..SQL import sql

class NodeGraphViewItem():
    def __init__(self):
        self.testText ="hello"

class NodeGraphViewList(QListWidget):
    def __init__(self, parent = None):
        super().__init__(parent)
        self.curNGItem = None
        self.addBlock = False

        self.setDragEnabled(True)
        self.setViewMode(QListView.ViewMode.IconMode)
        self.setResizeMode(QListView.ResizeMode.Adjust)

        self.ReadFromSQL()
        self.itemClicked.connect(self.OnClicked)
        self.itemDoubleClicked.connect(self.OnDoubleClicked)
        QListWidget.itemDoubleClicked
    def ReadFromFile(self):
        folderPath = Path(GetNodeLibPathStr())
        if folderPath.is_dir():
            for x in folderPath.iterdir():
                if x.is_dir():
                    file = x / "info.json"
                    with open(str(file), "r", encoding="utf-8") as f:
                        data = json.load(f)
                        name = data["name"]
                        workContext = WorkContextEnum[data["workContext"]]
                        savePath = data["savePath"]

                        self.AppendItem(name, workContext, savePath)

    def ReadFromSQL(self):
        path = GetSQLPathStr()
        db = sql.GetDB()
        rows = db.GetAllRow()
        for row in rows:
            name = row[0]
            workContext = WorkContextEnum[row[1]]
            savePath = row[2]
            # folderPath = 
            self.AppendItem(name, workContext, savePath)

    def OnClicked(self, item:QListWidgetItem) ->None:
        # FIXME: pass not QListWidgetItem will crash do not know why
        # is the object in cpp and python wrapper object life time inconsistnt of qt sometime??? 
        if(self.curNGItem is item):
            return
        self.curNGItem = item
        self.itemClicked.emit(item)        
        # data = item.data(QtCore.Qt.ItemDataRole.UserRole)
        # savePath = data["savePath"]

        # self.itemClicked.emit(savePath)
        # self.curNGItem = item;

    def OnDoubleClicked(self,item:QListWidgetItem) ->None:
        # if(self.curNGItem is item):
        #     return
        # self.curNGItem = item
        # self.itemDoubleClicked.emit(item)
        return

    def AddItem(self) ->None:
        # find a better way to implement that? a timer?
        presseL = QtGui.QGuiApplication.mouseButtons() & QtCore.Qt.MouseButton.LeftButton
        presseR = QtGui.QGuiApplication.mouseButtons() & QtCore.Qt.MouseButton.RightButton

        if not presseL:
            nodes = hou.selectedNodes()
            ngInfoEdit = NodeGraphicInfoEditorUI(parent = self)
            ngInfo = None
            infoToSave = SerializationInfo()
            if ngInfoEdit.exec():
                ngInfo = ngInfoEdit.GetData()
                print("=============={}================={}==================".format(ngInfo.name,ngInfo.desc))

                nodeLibPathStr = GetNodeLibPathStr()
                savePathStr = nodeLibPathStr + "/{}".format(ngInfo.name)

                infoToSave.name = ngInfo.name
                infoToSave.workContext = GetWorkContext(nodes[0])
                infoToSave.desc = ngInfo.desc
                infoToSave.savePath = savePathStr

                self.AppendItem(ngInfo.name,infoToSave.workContext,savePathStr)
                Serialization(nodes,infoToSave)
        self.addBlock = False

    def AppendItem(self, name:str, workContext:WorkContextEnum, savePath:str):
        item = QListWidgetItem(name)
        # TODO:image show
        scriptDir = Path(__file__).resolve().parent
        imagepath = scriptDir / "VOP_bxdf_pxrsurface.png"
        item.setIcon(QtGui.QIcon(str(imagepath)))
        item.setData(QtCore.Qt.ItemDataRole.UserRole,{"workContext":workContext.value,"savePath":savePath})
        self.addItem(item)

    """Override Functions"""
    def startDrag(self, supportedActions) ->None:
        item = self.currentItem()
        data = item.data(QtCore.Qt.ItemDataRole.UserRole)
        savePathStr = data["savePath"]
        workContext = data["workContext"]
        print("draging,the data:{}".format(savePathStr))
        print(workContext)

        mimeData = QtCore.QMimeData()
        mimeData.setText(savePathStr)
        mimeData.setData("x-workContext",str(workContext).encode())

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
