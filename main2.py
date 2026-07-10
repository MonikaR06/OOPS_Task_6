#Employee Management

# Base Class
class Employee:

    # Constructor
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    # Calculate salary
    def calculate_salary(self):
        return self.salary


# Regular Employee
class RegularEmployee(Employee):

    # Return fixed salary
    def calculate_salary(self):
        return self.salary


# Contract Employee
class ContractEmployee(Employee):

    # Constructor
    def __init__(self, name, hours, rate):
        self.name = name
        self.hours = hours
        self.rate = rate

    # Salary based on hours worked
    def calculate_salary(self):
        return self.hours * self.rate


# Manager
class Manager(Employee):

    # Constructor
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    # Salary with bonus
    def calculate_salary(self):
        return self.salary + self.bonus


# Create objects
e1 = RegularEmployee("Monika", 30000)
e2 = ContractEmployee("Priya", 120, 250)
e3 = Manager("Kumar", 50000, 10000)

# Display salaries
print(e1.name, "Salary:", e1.calculate_salary())
print(e2.name, "Salary:", e2.calculate_salary())
print(e3.name, "Salary:", e3.calculate_salary())