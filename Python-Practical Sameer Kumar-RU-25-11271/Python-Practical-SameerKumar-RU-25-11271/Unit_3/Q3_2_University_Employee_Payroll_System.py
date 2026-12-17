# Name        : Sameer Kumar
# Roll Number : RU-25-11271
# Unit        : 3 - Object-Oriented Programming in Python
# Question    : 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def role(self):
        return "Employee"

    def display_info(self):
        print(f"{self.emp_id:<7}{self.name:<16}{self.department:<14}{self.role():<12}"
              f"{self.calculate_salary():>12,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus

    def role(self):
        return "Full-Time"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def role(self):
        return "Part-Time"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance_pct / 100)  # stipend scaled by attendance

    def role(self):
        return "Intern"


def main():
    staff = [
        FullTimeEmployee("E101", "Dr. Anita Rao", "CSE", 60000, bonus=5000),
        FullTimeEmployee("E102", "Prof. Mohan Das", "Mathematics", 55000, hra_pct=18, da_pct=12, bonus=3000),
        FullTimeEmployee("E103", "Rakesh Verma", "Admin", 32000),
        PartTimeEmployee("E201", "Neha Singh", "CSE", 800, 60),
        PartTimeEmployee("E202", "Imran Khan", "Physics", 750, 48),
        Intern("E301", "Sameer Kumar", "CSE", 10000, 92),
        Intern("E302", "Pooja Sharma", "Library", 8000, 80),
    ]

    print("=" * 77)
    print("                 MONTHLY PAYROLL REPORT")
    print("=" * 77)
    print(f"{'ID':<7}{'Name':<16}{'Department':<14}{'Type':<12}{'Salary (Rs.)':>12}")
    print("-" * 77)
    total = 0
    for emp in staff:           # polymorphism: same call, different behaviour
        emp.display_info()
        total += emp.calculate_salary()
    print("-" * 77)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<49}{total:>12,.2f}")
    print("=" * 77)

    by_type = {}
    for emp in staff:
        by_type[emp.role()] = by_type.get(emp.role(), 0) + emp.calculate_salary()
    print("\nExpenditure by category:")
    for k, v in by_type.items():
        print(f"  {k:<10}: {v:>12,.2f}")


if __name__ == "__main__":
    main()
