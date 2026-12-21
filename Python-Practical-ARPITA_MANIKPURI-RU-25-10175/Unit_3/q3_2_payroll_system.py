# Name: ARPITA MANIKPURI | ERP/Roll No: RU-25-10175 | Unit: 3 | Question: 3.2
# University Employee & Payroll System (inheritance + polymorphism)

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"[{self.emp_id}] {self.name:<12} {self.department:<12} "
              f"{type(self).__name__:<18} Monthly: {self.calculate_salary():>10.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, bonus=0.0):
        super().__init__(emp_id, name, department, base_salary)
        self.bonus = bonus

    def calculate_salary(self):
        hra = 0.20 * self.base_salary
        da = 0.10 * self.base_salary
        return self.base_salary + hra + da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0.0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = attendance_factor   # between 0 and 1

    def calculate_salary(self):
        return round(self.base_salary * self.attendance_factor, 2)

def monthly_payroll(staff):
    print("\n===== Monthly Payroll Report =====")
    total = 0.0
    for emp in staff:                     # polymorphic calls
        emp.display_info()
        total += emp.calculate_salary()
    print("-" * 80)
    print(f"Total expenditure: {total:.2f}")

if __name__ == "__main__":
    staff = [
        FullTimeEmployee("FT01", "Anita", "Physics", 60000, bonus=5000),
        FullTimeEmployee("FT02", "Rahul", "Computer", 75000),
        PartTimeEmployee("PT01", "Meera", "Library", 300, 80),
        PartTimeEmployee("PT02", "Vikram", "Canteen", 250, 60),
        Intern("IN01", "Sneha", "Admin", 10000, 0.9),
        Intern("IN02", "Karan", "Research", 12000, 0.75),
    ]
    monthly_payroll(staff)
