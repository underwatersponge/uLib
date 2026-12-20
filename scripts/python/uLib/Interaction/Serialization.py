from pathlib import Path
import json


import hou
from ..Utility.Utility import *
from ..UI.NodeGraphicInfoEditor import NodeGraphicInfo

def Serialization(nodes, ngInfo:NodeGraphicInfo):
    if len(nodes) > 0 and ngInfo != None:
        rootPath = GetRootPath()
        configpath = rootPath / "Config/config.json"
        nodeLibPath = None
        with open(configpath,"r",encoding="utf-8") as f:
            data = json.load(f)
            nodeLibPath = data["NodeLibPath"]
        print(nodeLibPath)

        parNode = nodes[0].parent()
        ngName = ngInfo.name
        basePath = Path(nodeLibPath + "/{}".format(ngName))
        basePath.mkdir(parents=True,exist_ok=True)
        ngPath = str(basePath) +"/{}.cpio".format(ngName)

        parNode.saveItemsToFile(nodes, ngPath)
