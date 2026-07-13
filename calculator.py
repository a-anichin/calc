"""
Simple Calculator Application
A beginner-friendly GUI calculator for Windows 10.
Uses tkinter, which comes built-in with Python.
"""

import tkinter as tk
from tkinter import font


class Calculator:
    """A simple calculator class that handles all calculations."""
    
    def __init__(self):
        """Initialize the calculator with empty input."""
        self.current_input = ""  # Stores the current input from user
        self.result = 0          # Stores the result of calculations
        self.operation = None    # Stores the operation (+, -, ×, :)
        self.new_input = True    # Flag to indicate if new input is starting
    
    def add_digit(self, digit):
        """Add a digit to the current input."""
        if self.new_input:
            self.current_input = str(digit)
            self.new_input = False
        else:
            self.current_input += str(digit)
        return self.current_input
    
    def add_decimal(self):
        """Add a decimal point to the current input."""
        if self.new_input:
            self.current_input = "0."
            self.new_input = False
        elif "." not in self.current_input:
            self.current_input += "."
        return self.current_input
    
    def set_operation(self, op):
        """Set the operation and prepare for next number."""
        if self.current_input:
            self.result = float(self.current_input)
            self.current_input = ""
            self.operation = op
            self.new_input = True
    
    def get_display(self):
        """Get the string to display on the screen."""
        if self.operation is None:
            # No operation set yet, show current input or 0
            return self.current_input if self.current_input else "0"
        else:
            # Operation is set, show: first_number operation second_number
            return f"{int(self.result) if self.result == int(self.result) else self.result} {self.operation} {self.current_input}"
    
    def calculate(self):
        """Perform the calculation based on the stored operation."""
        if not self.current_input or not self.operation:
            return self.current_input
        
        try:
            second_num = float(self.current_input)
            
            # Perform the calculation based on the operation
            if self.operation == "+":
                result = self.result + second_num
            elif self.operation == "-":
                result = self.result - second_num
            elif self.operation == "×":
                result = self.result * second_num
            elif self.operation == ":":
                if second_num == 0:
                    return "Error: Div/0"
                result = self.result / second_num
            
            # Format result (remove unnecessary decimal places)
            if result == int(result):
                self.current_input = str(int(result))
            else:
                self.current_input = str(round(result, 10))
            
            self.operation = None
            self.new_input = True
            return self.current_input
        
        except ValueError:
            return "Error"
    
    def clear(self):
        """Clear all values and reset the calculator."""
        self.current_input = ""
        self.result = 0
        self.operation = None
        self.new_input = True
        return self.current_input


class CalculatorGUI:
    """Creates and manages the GUI for the calculator."""
    
    def __init__(self, root):
        """Initialize the GUI window and components."""
        self.root = root
        self.root.title("Simple Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        # Set background color to black
        self.root.configure(bg="#000000")
        
        # Create the calculator logic object
        self.calc = Calculator()
        
        # Create the display and buttons
        self.create_display()
        self.create_buttons()
    
    def create_display(self):
        """Create the display screen for the calculator."""
        # Create a frame for the display
        display_frame = tk.Frame(self.root, bg="#000000", height=100)
        display_frame.pack(fill=tk.BOTH, padx=10, pady=10)
        
        # Create the display label
        self.display_var = tk.StringVar(value="0")
        display_label = tk.Label(
            display_frame,
            textvariable=self.display_var,
            font=("Arial", 32, "bold"),
            bg="#000000",
            fg="#ffffff",
            anchor="e",
            padx=15,
            pady=20
        )
        display_label.pack(fill=tk.BOTH, expand=True)
    
    def create_buttons(self):
        """Create all the calculator buttons."""
        # Create a frame for the buttons
        button_frame = tk.Frame(self.root, bg="#000000")
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Define button layout (each row)
        buttons_layout = [
            ["7", "8", "9", ":"],
            ["4", "5", "6", "×"],
            ["1", "2", "3", "-"],
            ["0", ".", "=", "+"],
            ["Clear"]
        ]
        
        # Colors for different button types
        number_color = "#808080"      # Gray
        operator_color = "#ff9500"    # Orange
        equals_color = "#ff9500"      # Orange
        clear_color = "#d32f2f"       # Red
        text_color = "#ffffff"        # White
        
        # Create buttons from the layout
        for row_idx, row in enumerate(buttons_layout):
            for col_idx, btn_text in enumerate(row):
                # Determine button properties
                if btn_text == "Clear":
                    # Clear button spans the entire row
                    btn = tk.Button(
                        button_frame,
                        text=btn_text,
                        font=("Arial", 16, "bold"),
                        bg=clear_color,
                        fg=text_color,
                        activebackground="#b71c1c",
                        command=self.on_clear_click
                    )
                    btn.grid(row=row_idx, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)
                
                elif btn_text in ["+", "-", "×", ":"]:
                    # Operator buttons
                    btn = tk.Button(
                        button_frame,
                        text=btn_text,
                        font=("Arial", 16, "bold"),
                        bg=operator_color,
                        fg=text_color,
                        activebackground="#e68900",
                        command=lambda op=btn_text: self.on_operator_click(op)
                    )
                    btn.grid(row=row_idx, column=col_idx, sticky="nsew", padx=5, pady=5)
                
                elif btn_text == "=":
                    # Equals button
                    btn = tk.Button(
                        button_frame,
                        text=btn_text,
                        font=("Arial", 16, "bold"),
                        bg=equals_color,
                        fg=text_color,
                        activebackground="#e68900",
                        command=self.on_equals_click
                    )
                    btn.grid(row=row_idx, column=col_idx, sticky="nsew", padx=5, pady=5)
                
                else:
                    # Number buttons and decimal point
                    btn = tk.Button(
                        button_frame,
                        text=btn_text,
                        font=("Arial", 16, "bold"),
                        bg=number_color,
                        fg=text_color,
                        activebackground="#606060",
                        command=lambda digit=btn_text: self.on_number_click(digit)
                    )
                    btn.grid(row=row_idx, column=col_idx, sticky="nsew", padx=5, pady=5)
        
        # Make buttons grow to fill available space
        for i in range(5):
            button_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            button_frame.grid_columnconfigure(i, weight=1)
    
    def on_number_click(self, number):
        """Handle number button clicks."""
        if number == ".":
            self.calc.add_decimal()
        else:
            self.calc.add_digit(number)
        self.display_var.set(self.calc.get_display())
    
    def on_operator_click(self, operator):
        """Handle operator button clicks."""
        self.calc.set_operation(operator)
        self.display_var.set(self.calc.get_display())
    
    def on_equals_click(self):
        """Handle equals button click."""
        result = self.calc.calculate()
        self.display_var.set(result)
    
    def on_clear_click(self):
        """Handle clear button click."""
        result = self.calc.clear()
        self.display_var.set(result if result else "0")


def main():
    """Main function to run the calculator application."""
    root = tk.Tk()
    gui = CalculatorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
