try:
    from PySide6.QtCore import QObject,QEvent
    from PySide6.QtWidgets import QApplication
except ImportError:
    from PySide2.QtCore import QObject,QEvent
    from PySide2.QtWidgets import QApplication

import hou

from .Serialization import WorkContextEnum,DeSerialization

class DragFilter(QObject):
    def __init__(self):
        super().__init__()
        self.cacheWorkContext = WorkContextEnum.NoContext
        self.cacheSavePath = ""

    def DeSerializationNodes(self) ->None:
        DeSerialization(self.cacheWorkContext, self.cacheSavePath)

    """Override Function"""
    def eventFilter(self, watched, event) ->bool:
        if not hou.isUIAvailable() or not isinstance(event, QEvent):
            return False

        pane = hou.ui.paneTabUnderCursor()
        if not isinstance(pane, hou.NetworkEditor):
            return False 

        if event.type() == QEvent.Type.Drop:
            print("===================info to debug=================\n")
            mime = event.mimeData()
            if mime.hasText():
                self.cacheSavePath = mime.text()
            if mime.hasFormat("x-workContext"):
                bytedata = bytes(mime.data("x-workContext"))
                self.cacheWorkContext = WorkContextEnum(int(bytedata.decode()))
        import hdefereval
        if event.type() == QEvent.Type.Drop:
            hdefereval.executeDeferred(self.DeSerializationNodes)
            return True
        return False
