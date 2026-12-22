from pathlib import Path
import json


import hou
from ..Utility.Utility import *
from ..UI.NodeGraphicInfoEditor import NodeGraphicInfo

def Serialization(nodes, ngInfo:NodeGraphicInfo) ->None:
    if len(nodes) > 0 and ngInfo != None:
        nodeLibPathStr = GetNodeLibPathStr()

        parNode = nodes[0].parent()
        ngName = ngInfo.name
        basePath = Path(nodeLibPathStr + "/{}".format(ngName))
        basePath.mkdir(parents=True,exist_ok=True)
        ngPath = str(basePath) +"/{}.cpio".format(ngName)

        parNode.saveItemsToFile(nodes, ngPath)
