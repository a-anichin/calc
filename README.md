# Simple Calculator Application

A beginner-friendly graphical calculator application built with Python and tkinter for Windows 10.

## Features

- **Basic Operations**: Addition (+), Subtraction (-), Multiplication (*), Division (/)
- **Number Input**: Digits 0-9 and decimal point support
- **Clear Button**: Reset the calculator and start fresh
- **Equals Button**: Calculate and display the result
- **User-Friendly GUI**: Clean, intuitive interface with color-coded buttons
- **Error Handling**: Division by zero protection

## Requirements

- Python 3.6 or later (installed on Windows 10)
- tkinter (comes built-in with Python on Windows)

## How to Run

### Method 1: Using Command Prompt

1. Open **Command Prompt** (press `Win + R`, type `cmd`, press Enter)
2. Navigate to the project folder:
   ```
   cd d:\Alex\IT\projects\Kilo
   ```
3. Run the calculator:
   ```
   python calculator.py
   ```

### Method 2: Double-Click (If Python is in PATH)

1. Open File Explorer and navigate to the project folder
2. Double-click on `calculator.py`

### Method 3: Using Python IDLE

1. Right-click on `calculator.py`
2. Select "Open with" → "Python IDLE"
3. Press `F5` to run the script

## How to Use the Calculator

1. **Enter Numbers**: Click number buttons (0-9) to enter values
2. **Add Decimal**: Click the "." button to add a decimal point
3. **Choose Operation**: Click an operator button (+, -, *, /)
4. **Enter Second Number**: Enter the next number
5. **Get Result**: Click "=" to calculate
6. **Start Over**: Click "Clear" to reset the calculator

## Example Calculations

- **Simple Addition**: 5 + 3 = → Result: 8
- **Multiplication**: 7 * 4 = → Result: 28
- **Division**: 20 / 4 = → Result: 5
- **Decimals**: 3.5 + 2.5 = → Result: 6

## Code Structure

The application is organized into two main classes:

### `Calculator` Class
- Handles all calculation logic
- Stores current input, result, and operation
- Methods for adding digits, decimal points, and performing calculations

### `CalculatorGUI` Class
- Creates and manages the graphical interface
- Handles button clicks
- Updates the display with user input and results

## Customization

You can easily customize the calculator:

- **Change Colors**: Modify the color values in the `create_buttons()` method
- **Change Font Size**: Edit the font size in `create_display()` or button creation
- **Change Window Size**: Modify the `geometry()` value in `CalculatorGUI.__init__()`
- **Add More Operations**: Extend the `Calculator` class with additional logic

## Troubleshooting

### "ModuleNotFoundError: No module named 'tkinter'"
- Tkinter should come with Python by default on Windows
- Try reinstalling Python from [python.org](https://python.org) and ensure "tcl/tk and IDLE" is checked during installation

### Calculator window doesn't appear
- Make sure you're running the file correctly from Command Prompt
- Check that Python is properly installed on your system

## Author Notes

This calculator was designed to be simple and educational. It demonstrates:
- Basic GUI programming with tkinter
- Object-oriented design principles
- Event handling and callbacks
- Data validation and error handling

Perfect for beginners learning Python programming!
