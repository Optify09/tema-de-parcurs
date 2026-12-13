from employee import Employee
from manager import Manager

man1 = Manager("Alex", "2000", {"Code reviewer":"New"}, "Dev", "E58_Ciolan")
man1.display_employee()
emp1=Employee("Alin","5000")
emp1.display_employee()  
print("emp_count (Manager):", man1.emp_count)
print("emp_count (Employee):", emp1.emp_count)