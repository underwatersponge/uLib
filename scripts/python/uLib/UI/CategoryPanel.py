import hou

try:
    from PySide6.QtWidgets import QFrame,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QTreeWidgetItem
except ImportError:
    from PySide2.QtWidgets import QFrame,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QTreeWidgetItem

from .CategoryTree import CategoryTree

class CategoryPanel(QFrame):
    def __init__(self, parent = None):
        super().__init__(parent)
        self.setObjectName("CategoryPanel")
        # self.setMinimumWidth(200)
        # self.setMaximumWidth(300)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 16, 12, 16)
        layout.setSpacing(12)

        title = QLabel("分类")
        layout.addWidget(title)

        catMethon = QHBoxLayout()
        catMethon.setSpacing(8)
        for label,kind in [("+分组", "groups"), ("+标签", "tags")]:
            button = QPushButton(label)
            button.setAutoDefault(False)
            button.setToolTip("新建" + ("分组" if kind == "groups" else "标签"))
            catMethon.addWidget(button)
        layout.addLayout(catMethon)

        self.tree = CategoryTree()
        
        self.tree.setUpdatesEnabled(False)
        for i in range(5):
            self.tree.AddItem(self.tree, str(i), "hello", 0)
        self.tree.setUpdatesEnabled(True)

        layout.addWidget(self.tree)

        editAction = QHBoxLayout()
        for label, action in [("重命名", False), ("移除", True)]:
            button = QPushButton(label)
            button.setAutoDefault(False)
            editAction.addWidget(button)
        layout.addLayout(editAction)


