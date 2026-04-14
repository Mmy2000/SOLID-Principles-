# objects of a superclass should be replaceable with objects of its subclasses without breaking the application

class Employee:
    name = ""
    hours_worked = 0

    def calculate_salary(self):
        return self.hours_worked * 10  # Base salary calculation

class FullTimeEmployee(Employee):
    def calculate_salary(self):
        return super().calculate_salary() + 1000  # Full-time employees get a fixed bonus
    
class PartTimeEmployee(Employee):
    def calculate_salary(self):
        return super().calculate_salary() * 0.8  # Part-time employees are paid at a different rate

# This code violates the Liskov Substitution Principle because if we replace an Employee object with a FullTimeEmployee or PartTimeEmployee, the behavior of the calculate_salary method changes, which can lead to unexpected results.

from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, hours_worked):
        self.hours_worked = hours_worked

    @abstractmethod
    def calculate_salary(self):
        pass

class FullTimeEmployee(Employee):
    def calculate_salary(self):
        return self.hours_worked * 10 + 1000
    
class PartTimeEmployee(Employee):
    def calculate_salary(self):
        return self.hours_worked * 8
    
# Now, both FullTimeEmployee and PartTimeEmployee can be used interchangeably without breaking the application, adhering to the Liskov Substitution Principle.

# Example usage:
full_time_employee = FullTimeEmployee(40)
part_time_employee = PartTimeEmployee(20)
print(full_time_employee.calculate_salary())  # This will calculate the salary for a full-time employee
print(part_time_employee.calculate_salary())  # This will calculate the salary for a part-time employee