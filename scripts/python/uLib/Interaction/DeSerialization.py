import hou

from ..Utility.Utility import *

def DeSerialization() ->None:
    node = hou.selectedNodes()[0].parent()
    nodeLibPathStr = GetNodeLibPathStr()
    tempTest = nodeLibPathStr + "/Test/Test.cpio"
    node.loadItemsFromFile(tempTest)