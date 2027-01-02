from pathlib import Path
import json
import importlib

def LogWrite(log:str) ->None:
    try:
        rootPath = GetRootPath()
        with(rootPath / "default.log").open("a", encoding="utf-8") as stream:
            stream.write(log)
    except OSError:
        pass

def GetRootPath() ->Path:
    topPackage = importlib.import_module(__name__.split(".")[0])
    rootPath = Path(topPackage.__file__).resolve().parent
    return rootPath

def GetNodeLibPathStr() ->str:
        rootPath = GetRootPath()
        configpath = rootPath / "Config/config.json"
        nodeLibPath = None
        with open(configpath,"r",encoding="utf-8") as f:
            data = json.load(f)
            nodeLibPath = data["NodeLibPath"]
        return nodeLibPath
def GetSQLPathStr() ->str:
    return(GetNodeLibPathStr() + "/test.db");