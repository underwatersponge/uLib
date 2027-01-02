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
from ..SQL import sql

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
                background-color: #111111;
                border:1px solid #aaaaaa;
            }
            """
            )

        self.categoryPanel = CategoryPanel()
        self.splitter.addWidget(self.categoryPanel)
        self.viewport = Viewport()
        self.splitter.addWidget(self.viewport)
        self.infoView = InfoView()
        self.splitter.addWidget(self.infoView)

        self.vLayout.addWidget(self.splitter)
        self.setLayout(self.vLayout)

        self.viewport.NGListItemChanged.connect(self.OnNGListItemChanged)

    def Show(self) ->None:
        self.show()

    # def GetCurNGItem(self):
    #     return(self.viewport.GetCurNGItem())

    def OnNGListItemChanged(self,item:QtWidgets.QListWidgetItem):
        data = item.data(QtCore.Qt.ItemDataRole.UserRole)
        savePath = data["savePath"]
        file = savePath + "/info.json"
        print(file)
        name = ""
        workContext = ""
        desc = ""
        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)
            name = data["name"]
            workContext = data["workContext"]
            desc = data["desc"]
        self.infoView.Refresh(name, workContext,desc)

    """Override Functions"""
    def closeEvent(self, event) ->None:
        sql.CloseDB()
        QtWidgets.QApplication.instance().removeEventFilter(self.dragfilter)
