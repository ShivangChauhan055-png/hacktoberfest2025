import math

class Calculator:
    """
    A comprehensive calculator with basic and advanced operations
    """
    
    def __init__(self):
        self.history = []
        self.last_result = 0
    
    def add(self, a, b):
        """Addition"""
        result = a + b
        self.record_operation(f"{a} + {b}", result)
        return result
    
    def subtract(self, a, b):
        """Subtraction"""
        result = a - b
        self.record_operation(f"{a} - {b}", result)
        return result
    
    def multiply(self, a, b):
        """Multiplication"""
        result = a * b
        self.record_operation(f"{a} × {b}", result)
        return result
    
    def divide(self, a, b):
        """Division"""
        if b == 0:
            raise ValueError("Cannot divide by zero!")
        result = a / b
        self.record_operation(f"{a} ÷ {b}", result)
        return result
    
    def power(self, a, b):
        """Exponentiation"""
        result = a ** b
        self.record_operation(f"{a} ^ {b}", result)
        return result
    
    def square_root(self, a):
        """Square root"""
        if a < 0:
            raise ValueError("Cannot calculate square root of negative number!")
        result = math.sqrt(a)
        self.record_operation(f"√{a}", result)
        return result
    
    def percentage(self, a, b):
        """Calculate percentage: a% of b"""
        result = (a / 100) * b
        self.record_operation(f"{a}% of {b}", result)
        return result
    
    def factorial(self, n):
        """Calculate factorial"""
        if n < 0:
            raise ValueError("Cannot calculate factorial of negative number!")
        if n > 100:
            raise ValueError("Number too large for factorial calculation!")
        result = math.factorial(int(n))
        self.record_operation(f"{int(n)}!", result)
        return result
    
    def sin(self, x):
        """Sine (in degrees)"""
        result = math.sin(math.radians(x))
        self.record_operation(f"sin({x}°)", result)
        return result
    
    def cos(self, x):
        """Cosine (in degrees)"""
        result = math.cos(math.radians(x))
        self.record_operation(f"cos({x}°)", result)
        return result
    
    def tan(self, x):
        """Tangent (in degrees)"""
        result = math.tan(math.radians(x))
        self.record_operation(f"tan({x}°)", result)
        return result
    
    def logarithm(self, x, base=10):
        """Logarithm (default base 10)"""
        if x <= 0:
            raise ValueError("Cannot calculate logarithm of zero or negative number!")
        if base == 10:
            result = math.log10(x)
            self.record_operation(f"log({x})", result)
        elif base == math.e:
            result = math.log(x)
            self.record_operation(f"ln({x})", result)
        else:
            result = math.log(x, base)
            self.record_operation(f"log₍{base}₎({x})", result)
        return result
    
    def record_operation(self, operation, result):
        """Record operation in history"""
        self.history.append(f"{operation} = {result}")
        self.last_result = result
    
    def show_history(self):
        """Display calculation history"""
        if not self.history:
            print("No calculations yet!")
            return
        
        print("\n📊 Calculation History:")
        print("-" * 30)
        for i, calc in enumerate(self.history[-10:], 1):  # Show last 10
            print(f"{i:2d}. {calc}")
        
        if len(self.history) > 10:
            print(f"... and {len(self.history) - 10} more calculations")
    
    def clear_history(self):
        """Clear calculation history"""
        self.history.clear()
        self.last_result = 0
        print(" History cleared!")

def display_menu():
    """Display calculator menu"""
    print("\n Python Calculator ")
    print("=" * 40)
    print("Basic Operations:")
    print("1.  Addition (+)")
    print("2.  Subtraction (-)")
    print("3.  Multiplication (×)")
    print("4.  Division (÷)")
    print("5.  Power (^)")
    print("6.  Square Root (√)")
    print("7.  Percentage (%)")
    print("\nAdvanced Operations:")
    print("8.  Factorial (!)")
    print("9.  Sine (sin)")
    print("10. Cosine (cos)")
    print("11. Tangent (tan)")
    print("12. Logarithm (log)")
    print("13. Natural Log (ln)")
    print("\nUtility Options:")
    print("14. Show History")
    print("15. Clear History")
    print("16. Use Last Result")
    print("0.  Exit")
    print("-" * 40)

def get_number(prompt):
    """Get a valid number from user"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print(" Invalid input! Please enter a valid number.")

def get_two_numbers():
    """Get two numbers from user"""
    a = get_number("Enter first number: ")
    b = get_number("Enter second number: ")
    return a, b

def main():
    """Main calculator program"""
    calc = Calculator()
    
    print("🎉 Welcome to the Python Calculator!")
    print("Perform calculations with ease and keep track of your history!")
    
    while True:
        display_menu()
        
        try:
            choice = input("Select an option (0-16): ").strip()
            
            if choice == '0':
                print("\n Thank you for using Python Calculator! Goodbye!")
                break
            
            elif choice == '1':  # Addition
                a, b = get_two_numbers()
                result = calc.add(a, b)
                print(f"Result: {a} + {b} = {result}")
            
            elif choice == '2':  # Subtraction
                a, b = get_two_numbers()
                result = calc.subtract(a, b)
                print(f"Result: {a} - {b} = {result}")
            
            elif choice == '3':  # Multiplication
                a, b = get_two_numbers()
                result = calc.multiply(a, b)
                print(f"Result: {a} × {b} = {result}")
            
            elif choice == '4':  # Division
                a, b = get_two_numbers()
                result = calc.divide(a, b)
                print(f"Result: {a} ÷ {b} = {result}")
            
            elif choice == '5':  # Power
                a = get_number("Enter base number: ")
                b = get_number("Enter exponent: ")
                result = calc.power(a, b)
                print(f"Result: {a} ^ {b} = {result}")
            
            elif choice == '6':  # Square Root
                a = get_number("Enter number: ")
                result = calc.square_root(a)
                print(f"Result: √{a} = {result}")
            
            elif choice == '7':  # Percentage
                a = get_number("Enter percentage: ")
                b = get_number("Enter number: ")
                result = calc.percentage(a, b)
                print(f"Result: {a}% of {b} = {result}")
            
            elif choice == '8':  # Factorial
                a = get_number("Enter number: ")
                result = calc.factorial(a)
                print(f"Result: {int(a)}! = {result}")
            
            elif choice == '9':  # Sine
                a = get_number("Enter angle in degrees: ")
                result = calc.sin(a)
                print(f"Result: sin({a}°) = {result}")
            
            elif choice == '10':  # Cosine
                a = get_number("Enter angle in degrees: ")
                result = calc.cos(a)
                print(f"Result: cos({a}°) = {result}")
            
            elif choice == '11':  # Tangent
                a = get_number("Enter angle in degrees: ")
                result = calc.tan(a)
                print(f"Result: tan({a}°) = {result}")
            
            elif choice == '12':  # Logarithm
                a = get_number("Enter number: ")
                base_choice = input("Use base 10? (y/n): ").lower().strip()
                if base_choice in ['y', 'yes']:
                    result = calc.logarithm(a)
                    print(f"Result: log({a}) = {result}")
                else:
                    base = get_number("Enter base: ")
                    result = calc.logarithm(a, base)
                    print(f"Result: log₍{base}₎({a}) = {result}")
            
            elif choice == '13':  # Natural Log
                a = get_number("Enter number: ")
                result = calc.logarithm(a, math.e)
                print(f"Result: ln({a}) = {result}")
            
            elif choice == '14':  # Show History
                calc.show_history()
            
            elif choice == '15':  # Clear History
                calc.clear_history()
            
            elif choice == '16':  # Use Last Result
                if calc.last_result != 0:
                    print(f"Last result: {calc.last_result}")
                    print("You can now use this in your next calculation!")
                else:
                    print("No previous result available!")
            
            else:
                print("Invalid choice! Please select a number from 0-16.")
        
        except ValueError as e:
            print(f" Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
        
        input("\n Press Enter to continue...")

if __name__ == "__main__":
    main()
