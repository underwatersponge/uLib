from pathlib import Path
import importlib

# __path__
rootPath = Path(__file__).resolve().parents[1]

def LogWrite(log):
    try:
        with(rootPath / "default.log").open("a", encoding="utf-8") as stream:
            stream.write(log)
    except OSError:
        pass

def GetRootPath():
    topPackage = importlib.import_module(__name__.split(".")[0])
    rootPath = Path(topPackage.__file__).resolve().parent
    return rootPath