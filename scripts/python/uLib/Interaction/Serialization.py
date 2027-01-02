from pathlib import Path
import json
import enum
from dataclasses import dataclass

import hou

from ..Utility.Utility import *
from ..UI.NodeGraphicInfoEditor import NodeGraphicInfo
from ..SQL import sql

class WorkContextEnum(enum.Enum):
    NoContext = -1
    Chop = 0
    ChopNet = 1
    Cop = 2
    Cop2 = 3
    CopNet = 4
    Data = 5
    Director = 6
    Dop = 7
    Driver = 8
    Lop = 9
    Manager = 10
    Object = 11
    shop = 12
    Sop = 13
    Top = 14
    Topnet = 15
    Vop = 16
    VopNet = 17
    
    def AsStr(self) ->str:
        return self.name

@dataclass
class SerializationInfo():
    name:str = "noName"
    workContext: WorkContextEnum = WorkContextEnum.NoContext
    desc:str = "noDesc"
    savePath:str = "noPath"

    def GetDict(self)->dict:
        return{"name":self.name,
               "workContext":self.workContext.AsStr(),
               "desc":self.desc,
               "savePath":self.savePath}

    def GetDictBase(self)->dict:
        return{"name":self.name,
               "workContext":self.workContext.AsStr(),
               "savePath":self.savePath
               }

def GetWorkContext(node:hou.Node) ->WorkContextEnum:
    workContext = WorkContextEnum.NoContext
    if node != None:
        workContext = WorkContextEnum[node.type().category().name()]

    return(workContext)

def Serialization(nodes, infoToSave:SerializationInfo) ->None:
    if len(nodes) > 0 and infoToSave != None:
        nodeLibPathStr = GetNodeLibPathStr()

        parNode = nodes[0].parent()
        basePath = Path(nodeLibPathStr + "/{}".format(infoToSave.name))
        basePath.mkdir(parents=True,exist_ok=True)

        infofile = Path(str(basePath) + "/info.json")
        with open(infofile, "w", encoding="utf-8") as f:
            json.dump(infoToSave.GetDict(), f, indent=4)
            
        ngPath = str(basePath) +"/{}.cpio".format(infoToSave.name)
        parNode.saveItemsToFile(nodes, ngPath)

        sql.GetDB().AddRow(*list(infoToSave.GetDictBase().values()))

def DeSerialization(workContext: WorkContextEnum, path:str) ->None:
    node = None
    selectedNodes = hou.selectedNodes()
    if(selectedNodes and selectedNodes[0] != None):
        node = selectedNodes[0]
    else:
        pane = hou.ui.paneTabUnderCursor()
        node = pane.currentNode()
   
    curWorkContext = GetWorkContext(node)
    if workContext != curWorkContext:
        print("Waring:please drag in right workcontext!!")
        return
    name = path.split("/")[-1]
    pathStr = path + "/{}.cpio".format(name,name)
    node.parent().loadItemsFromFile(pathStr)
