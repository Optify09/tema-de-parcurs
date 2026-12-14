from employee import Employee

def test_display_employee(capsys):
    emp1=Employee("Alin","5000")
    emp1.display_employee()
    output = capsys.readouterr().out
    assert "Alin" in output
    assert "5000" in output

def test_display_emp_count(capsys):
    emp1=Employee("Alin","5000")
    emp1.display_emp_count()
    output = capsys.readouterr().out
    assert f"is {Employee.emp_count}" in output

def test_del_employee():
    emp1 = Employee("Alin", "5000")
    before = Employee.emp_count
    del emp1
    assert before == Employee.emp_count + 1

def test_employee_saves_attributes():
    emp1 = Employee("Alin", "5000")
    assert "Alin" == emp1.name
    assert "5000" == emp1.salary

def test_modify_task():
    emp1 = Employee("Alin", "5000")
    emp1.modify_task("Fix code login", "In progress")
    assert "In progress" == emp1.tasks["Fix code login"]