import sys


class Menu():
    """
    Class to handle the menu display for the calculator application.
    """

    def print_menu(self):
        """
        Prints the available operations and additional options for the user.
        """
        print("""
    Select operation:             Other options:

    1. Addition                   R. Reset memory
    2. Subtraction                M. Current memory
    3. Multiplication             P. Print menu
    4. Division                   E. Exit
    5. (N)th Root of a number
    """)


class Calculator():
    """
    Class to perform arithmetic operations and manage memory.
    """

    def __init__(self):
        """
        Initialize the Calculator with Menu and the memory of 0.
        """
        self.memory = 0
        self.menu = Menu()

    def addition(self, num):
        """
        Adds the number to a memory.

        Parameters:
            num (float) : The number to add.

        Returns:
            float: The updated memory after addition.
        """
        self.memory += num
        return self.memory

    def subtraction(self, num):
        """
        Subtracts the number from a memory.

        Parameters:
            num (float) : The number to subtract.

        Returns:
            float: The updated memory after subtraction.
        """
        self.memory -= num
        return self.memory

    def multiplication(self, num):
        """
        Multiply the memory by the number.

        Parameters:
            num (float) : The number to multiply by.

        Returns:
            float: The updated memory after multiplication.
        """
        self.memory *= num
        return self.memory

    def division(self, num):
        """
        Divides the memory from the number.

        Parameters:
            num (float) : The number to divide by.

        Returns:
            None: If division by 0 occurs.
            float: The updated memory after division
        """
        if num == 0:
            print("Can't divide by zero. Division is invalid")
            return self.memory
        else:
            self.memory /= num
            return self.memory

    def root_n(self, num):
        """
        Calculate the (n) root of the memory.

        Parameters:
            num (float) : The number to add

        Returns:
            None: If memory is less than 0.
            float: The updated memory after adding addition.
        """
        if self.memory < 0:
            print("Cannot take root of a negative number.")
            return self.memory
        self.memory = self.memory ** (1 / num)
        return self.memory

    def reset_memory(self):
        """
        Resets the memory to 0.
        """
        self.memory = 0
        print("Memory reset to 0")

    def return_memory(self):
        """
        Returns the current memory value.

        Returns:
            float: The current memory value.

        """
        return self.memory


class Operations():
    """
    Class to manage the user interface and menu.
    """

    def __init__(self):
        """
        Initialize the Operations with the Menu and Calculator.
        """
        self.calculator = Calculator()
        self.menu = Menu()

    def perform_operations(self, user_input, num):
        """
        Executes the arithmetic operations based on user input.

        Parameters:
            user_input (int): Operation choise from the user.
            num (float): The number to operate on.
        """
        if user_input == 1:
            print(f"Result: {self.calculator.addition(num)}")
        elif user_input == 2:
            print(f"Result: {self.calculator.subtraction(num)}")
        elif user_input == 3:
            print(f"Result: {self.calculator.multiplication(num)}")
        elif user_input == 4:
            print(f"Result: {self.calculator.division(num)}")
        else:
            print(f"Result: {self.calculator.root_n(num)}")

    def other_operations(self, user_input):
        """
        Executes the additional operations.

        Parameters:
            user_input (str): The user input for operation such as reset, memory check, exit or menu.
        """
        if user_input == "R":
            self.calculator.reset_memory()
        elif user_input == "M":
            print(f"Current memory: {self.calculator.return_memory()}")
        elif user_input == "E":
            sys.exit("Exiting the calculator\n")
        elif user_input == "P":
            self.menu.print_menu()
            print(f"Current memory: {self.calculator.return_memory()}")


class CalculatorApp():
    """
    Class for running the application and handle user interactions.
    """

    def __init__(self):
        """
        Initializes the CalculatorApp with a Calculator instance and Menu.
        """
        self.operation = Operations()
        self.menu = Menu()

    def show_menu(self):
        """
        Display the calculator menu for the user.
        """
        self.menu.print_menu()

    def run_operations(self):
        """
        Main loop to handle user input and execute operations
        """
        while True:
            try:
                user_input = input("\nEnter choice: ").strip().upper()

                if user_input.isdigit() and int(user_input) in range(1, 6):
                    num = float(input("Enter number: "))
                    self.operation.perform_operations(int(user_input), num)
                elif user_input in ["R", "M", "P", "E"]:
                    self.operation.other_operations(user_input)
                else:
                    print(
                        "Invalid input. Please enter a valid number. Choose from (1-5) or (R, M, P, E)")
            except ValueError:
                continue


def main():
    """Main function to start the Calculator application.
    """
    _CalculatorApp = CalculatorApp()
    _CalculatorApp.show_menu()
    _CalculatorApp.run_operations()


if __name__ == "__main__":
    main()
