from employee import Employee

class Manager(Employee):
    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        self.tasks = task
        self.position = position
        self.department = department
        Manager.mgr_count+=1

    def display_employee(self):
        print("Position: ", self.position)

    def __del__(self):
        super().__del__()
        Manager.mgr_count-=1

if __name__ == "__main__":
    man1 = Manager("Alex", "5000", {"Code reviewer":"New"}, "Dev", "E58_Ciolan")
    man1.display_employee()