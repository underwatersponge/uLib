try:
    from PySide6.QtCore import QObject,QEvent
    from PySide6.QtWidgets import QApplication
except ImportError:
    from PySide2.QtCore import QObject,QEvent
    from PySide2.QtWidgets import QApplication

import hou

from .DeSerialization import DeSerialization

class DragFilter(QObject):
    def __init__(self):
        super().__init__()

    def DeSerializationNodes(self) ->None:
        DeSerialization()

    """Override Function"""
    def eventFilter(self, watched, event) ->bool:
        if not isinstance(event, QEvent):
            return False
        if not hou.isUIAvailable():
            return False
        
        pane = hou.ui.paneTabUnderCursor()
        if not isinstance(pane, hou.NetworkEditor):
            return False 
        # make only trigger once? how to?
        import hdefereval
        if event.type() == QEvent.Type.Drop:
            hdefereval.executeDeferred(self.DeSerializationNodes)
            return True
        return False