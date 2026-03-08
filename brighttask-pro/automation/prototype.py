from brighttask_pro.tasks import TaskManager
class TaskAutomation:
    def __init__(self):
        self.task_manager = TaskManager()

    def add_task(self, task):
        self.task_manager.add_task(task)

    def run_task(self, task_id):
        self.task_manager.run_task(task_id)

    def save_tasks(self):
        self.task_manager.save_tasks()