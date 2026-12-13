from employee import Employee
from manager import Manager

def test_manager_is_employee():
    m = Manager("Andrei", "3000", {"Sprint planning": "In progress"},"QA", "E58_Ciolan")
    assert isinstance(m, Employee)  

def test_creating_manager_increments_count():
    before_mgr_count = Manager.mgr_count
    before_emp_count = Employee.emp_count
    m = Manager("Andrei", "3000", {"Sprint planning": "In progress"},"QA", "E58_Ciolan")
    assert Manager.mgr_count == before_mgr_count + 1
    assert Employee.emp_count == before_emp_count + 1

def test_creating_employee_not_increments_mgr_count():
    before_mgr_count = Manager.mgr_count
    before_emp_count = Employee.emp_count
    e = Employee("Calin", "1500")
    assert Manager.mgr_count == before_mgr_count
    assert Employee.emp_count == before_emp_count+1

def test_deleting_manager_decrements_mgr_count_emp_count():
    m = Manager("Andrei", "3000", {"Sprint planning": "In progress"},"QA", "E58_Ciolan")
    before_mgr_count = Manager.mgr_count
    before_emp_count = Employee.emp_count
    del m
    assert Manager.mgr_count == before_mgr_count - 1
    assert Employee.emp_count == before_emp_count - 1

def test_display_prints_position(capsys):
    m = Manager("Andrei", "3000", {"Sprint planning": "In progress"},"QA", "E58_Ciolan")
    m.display_employee()
    output = capsys.readouterr().out
    assert "QA" in output
    assert "Andrei" not in output
    assert "3000" not in output
    assert "Sprint planning" not in output
    assert "E58_Ciolan" not in output

def test_manager_saves_attributes():
    m = Manager("Andrei", "3000", {"Sprint planning": "In progress"},"QA", "E58_Ciolan")
    assert m.name == "Andrei"
    assert m.salary == "3000"
    assert m.tasks == {"Sprint planning": "In progress"}
    assert m.position == "QA"
    assert m.department == "E58_Ciolan"