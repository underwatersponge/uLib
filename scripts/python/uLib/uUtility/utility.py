from pathlib import Path

# __path__
rootPath = Path(__file__).resolve().parents[1]

def LogWrite(log):
    try:
        with(rootPath / "default.log").open("a", encoding="utf-8") as stream:
            stream.write(log)
    except OSError:
        pass

