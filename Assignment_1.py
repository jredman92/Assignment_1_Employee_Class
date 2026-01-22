"""
Jaymie Redman
Assignment 1 - Employee Class
Jan 14, 2026

This assignment creates an Employee class that displays 3 employees already in
the system and prompts user to create a 4th employee using constructors,
mutators, and accessors to define their name, pay, employee number, and shift
while also handling errors.
"""

from enum import Enum


class Shift(Enum):
    DAY = 1
    SWING = 2
    NIGHT = 3
    
    
class EmpNumError(Exception):
    """Error raised when employee is outside 100-999 range"""
    pass


class Employee:
    """Shows Employee with name, number, pay rate, benefits, and shift."""
    DEFAULT_NAME = "unidentified"
    DEFAULT_NUMBER = 999
    DEFAULT_PAY_RATE = 0.00
    DEFAULT_SHIFT = Shift.DAY
    
    def __init__(self, name=DEFAULT_NAME, number=DEFAULT_NUMBER,
                 pay_rate = DEFAULT_PAY_RATE, shift: Shift=DEFAULT_SHIFT):
        self.name = None
        self.number = None
        self.pay_rate = None
        self.benefits = None
        self.shift = None
        
        self.set_name(name)
        self.set_number(number)
        self.set_pay_rate(pay_rate)
        self.set_shift(shift)
        
    # Mutators
    def set_name(self, name):
        """Set the employee's name"""
        if isinstance(name, str) and len(name.strip()) > 0:
            self.name = name.strip()
            return True
        return False
    
    def set_number(self, number):
        """Set the employee's number between 100 - 999"""
        if self._valid_number(number):
            self.number = int(number)
            self.benefits = self.determine_benefits()
            return True
        else:
            self.number = Employee.DEFAULT_NUMBER
            self.benefits = self.determine_benefits()
            return False
    
    def set_pay_rate(self, pay_rate):
        """Set the employee's pay rate"""
        if isinstance(pay_rate, (int, float)) and pay_rate >= 0:
            self.pay_rate = float(pay_rate)
            return True
        return False
    
    def set_shift(self, shift: Shift):
        """Set employee's shift"""
        if isinstance(shift, Shift):
            self.shift = shift
            return True
        return False
    
    # Accessors
    def get_name(self):
        """Return employee's name"""
        return self.name
    
    def get_number(self):
        """Return employee's number"""
        return self.number
    
    def get_pay_rate(self):
        """Return employee's pay rate"""
        return self.pay_rate
    
    def get_benefits(self):
        """Return True if employee has benefits, False if not"""
        return self.benefits
    
    def get_shift(self):
        """Return employee's shift"""
        return self.shift
    
    # Helpers
    def determine_benefits(self):
        """Determine if employee qualifies for benefits"""
        return self.number < 500
    
    @staticmethod
    def _valid_number(num):
        """Validate employee's number is in specified range"""
        return (isinstance(num, (int, float)) and num == int(num) and
                100 <= int(num) <= 999)
    
    def __str__(self):
        benefits_str = "Benefits" if self.benefits else "No benefits"
        return (f"{self.name} #{self.number} ({benefits_str})\n"
                f"Shift: {self.shift.name}\n"
                f"PayRate: ${self.pay_rate:.2f}")
    
# Helper for user input
def validate_empnum():
    while True:
        try:
            inp = input("Enter employee number (100-999): ").strip()
            num = int(inp)
            if 100 <= num <= 999:
                return num
            raise EmpNumError("Number must be between 100 and 999.")
        except ValueError:
            print("Error: Please enter digits only.")
        except EmpNumError as e:
            print(f"\nError: {e}")
        print("Try Again.\n")
        

def main():
    """Program's main function. Sets   predeterimined employees and prompts
    user to enter in a 4th employee"""
    
    # Employee 1: Default
    emp1 = Employee()
    print("\nEmployee 1 (Default):")
    print(emp1)
    print()
    
    # Employee 2: Valid
    emp2 = Employee("Tom Jones", 374, 14.75, Shift.DAY)
    print("Employee 2:")
    print(emp2)
    print()
    
    # Employee 3: Invalid number. Defaults to 999
    emp3 = Employee("Jim Smith", 99877, 16.00,
                    Shift.SWING)
    print("Employee 3 (Invalid Number):")
    print(emp3)
    print()
    
    # Employee 4: User input
    print("Enter info for Employee 4:")
    name = input("Name: ").strip() or Employee.DEFAULT_NAME
    number = validate_empnum()
    
    pay_str = input("Pay rate: ").strip()
    try:
        pay_rate = float(pay_str)
        if pay_rate < 0:
            raise ValueError
    except ValueError:
        print("Invalid pay rate - using default $0.00")
        pay_rate = Employee.DEFAULT_PAY_RATE
        
    print("Shift: 1=DAY, 2=SWING, 3=NIGHT")
    while True:
        try:
            choice = int(input("Shift (1-3): "))
            shift = Shift(choice)
            break
        except (ValueError, KeyError):
            print("\nEnter 1, 2, or 3.")
            
    emp4 = Employee(name, number, pay_rate, shift)
    print("\nEmployee 4:")
    print(emp4)
    
    
if __name__ == "__main__":
    main()
    
    
r"""
C:\Users\jredm\PycharmProjects\Foothill\.venv\Scripts\python.exe C:\Users\jredm\PycharmProjects\Module1\Assignment_1.py

Employee 1 (Default):
unidentified #999 (No benefits)
Shift: DAY
PayRate: $0.00

Employee 2:
Tom Jones #374 (Benefits)
Shift: DAY
PayRate: $14.75

Employee 3 (Invalid Number):
Jim Smith #999 (No benefits)
Shift: SWING
PayRate: $16.00

Enter info for Employee 4:
Name: Julia
Enter employee number (100-999): 1

Error: Number must be between 100 and 999.
Try Again.

Enter employee number (100-999): 4444

Error: Number must be between 100 and 999.
Try Again.

Enter employee number (100-999): 123
Pay rate: 18.20
Shift: 1=DAY, 2=SWING, 3=NIGHT
Shift (1-3): 4

Enter 1, 2, or 3.
Shift (1-3): 2

Employee 4:
Julia #123 (Benefits)
Shift: SWING
PayRate: $18.20

Process finished with exit code 0
"""


    
    
    
    
    
    
    
    