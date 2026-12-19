"""
Name: Leeja Sahu
Roll Number: Ru-25-10749
Unit: Unit 3
Question: 3.2 - University Employee & Payroll System
"""
class Employee:
    def __init__(self, emp_id: str, name: str, department: str, base_salary: float):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self) -> float:
        return self.base_salary

    def display_info(self) -> str:
        return f"{self.emp_id} | {self.name} | {self.department} | Pay: {self.calculate_salary():.2f}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra=0.2, da=0.1, bonus=5000.0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self) -> float:
        return self.base_salary * (1 + self.hra + self.da) + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate: float, hours_worked: float):
        super().__init__(emp_id, name, department, 0.0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self) -> float:
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend: float, attendance_factor: float = 1.0):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = attendance_factor

    def calculate_salary(self) -> float:
        return self.base_salary * self.attendance_factor

def main():
    staff = [
        FullTimeEmployee("E101", "Dr. Rao", "CSE", 60000),
        PartTimeEmployee("E102", "Neha", "Library", 500, 40),
        Intern("E103", "Kabir", "AI Lab", 15000, 0.9),
    ]
    total_expenditure = 0.0
    print("=== MONTHLY PAYROLL REPORT ===")
    for emp in staff:
        pay = emp.calculate_salary()
        total_expenditure += pay
        print(emp.display_info())
    print(f"Total Expenditure: {total_expenditure:.2f}")

if __name__ == "__main__":
    main()
