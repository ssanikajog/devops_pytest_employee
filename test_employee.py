from employee import employee_details

def test_employee_details () :
    expected_output = (
        f"Employee Name: Alice\n"
        f"Employee ID: E1001\n"
        f"Department: IT\n"
        f"Salary: 55000\n"
    )

    assert employee_details("Alice", "E1001", "IT", "55000" == expected_output)