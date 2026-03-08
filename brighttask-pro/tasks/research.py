from brighttask_pro.tasks import common_business_tasks

# Analyze existing business tasks and identify specific ones for automation
class TaskResearch:
    @staticmethod
    def refine_specific_tasks(tasks):
        specific_tasks = []
        for task in tasks:
            if task.is_repetitive and task.is_value_add:
                specific_tasks.append(task)
        return specific_tasks

# Example task data class
class Task:
    def __init__(self, name, is_repetitive, is_value_add):
        self.name = name
        self.is_repetitive = is_repetitive
        self.is_value_add = is_value_add

# Simulate task data
sample_tasks = [Task('Invoice Processing', True, True), Task('Data Entry', True, True), Task('Reimbursement Request Approval', True, False)]

# Refine specific tasks
refined_tasks = TaskResearch.refine_specific_tasks(sample_tasks)
        for task in refined_tasks:
            print(task.name)