import sqlite3
try:
    from ..Utility.Utility import *
except:
    pass

class SQL():
    def __init__(self, path:str):
        self.conn = sqlite3.connect(path)
        self.conn.row_factory = sqlite3.Row
        self.InitTables()

    def InitTables(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS nodelib(
                name TEXT NOT NULL,
                workContext TEXT NOT NULL,
                savePath TEXT NOT NULL
            )
        """)

        self.conn.commit()

    def AddRow(self, name: str, workContext: str, savePath: str)-> int:
        cur = self.conn.execute(
            "INSERT INTO nodelib (name, workContext, savePath) VALUES (?, ?, ?)",
            (name, workContext, savePath)
        )
        self.conn.commit()
        return cur.lastrowid

    def GetAllRow(self)-> list[sqlite3.Row]:
        return self.conn.execute(
            "SELECT name, workContext, savePath FROM nodelib ORDER BY name"
        ).fetchall()

    def FindByName(self, name:str):
        return self.conn.execute(
            "SELECT * FROM nodelib WHERE name = ?",(name)
        ).fetchone()

    def DeleteAllRow(self) ->None:
        cur = self.conn.cursor()
        cur.execute("DELETE FROM nodelib")
        self.conn.commit()

    def DeleteByName(self, name:str):
        self.conn.execute("DELETE FROM nodelib WHERE name = ?", (name))
        self.conn.commit()

    def Close(self):
        self.conn.close()

# ======================================== #
db: SQL = None
def GetDB()-> SQL:
    global db
    if db is None:
        path = None
        try:
            path = GetSQLPathStr()
        except:
            path = "E:/Temp/Atempfortest/test.db"
        db = SQL(path)
    return db

def CloseDB():
    global db
    if db is not None:
        db.Close()
        db = None

