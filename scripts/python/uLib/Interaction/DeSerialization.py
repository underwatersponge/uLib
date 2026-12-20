import hou

def DeSerialization():
    node = hou.selectedNodes()[0].parent()
    node.loadItemsFromFile("E:/Temp/Atempfortest/test.cpio")