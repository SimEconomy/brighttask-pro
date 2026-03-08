from brighttask_pro.ui.base_ui import BaseUI
from brighttask_pro.ui.components import Button, TextEntry

class TaskAutomationUI(BaseUI):
    def __init__(self):
        super().__init__()
        self.main_window = self.add_window(title='Task Automation Tool', size=(800, 600))
        self.add_task_button = Button(self.main_window, 'Add Task', position=(20, 20), callback=self.add_task)
        self.task_list = TextEntry(self.main_window, position=(20, 60))

    def add_task(self, event):
        pass
    