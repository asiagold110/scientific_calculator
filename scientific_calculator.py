import tkinter as tk
from tkinter import ttk
import math

class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        # Variable to store current calculation
        self.current = ""
        
        # Create display
        self.display = ttk.Entry(root, justify="right", font=("Arial", 20))
        self.display.grid(row=0, column=0, columnspan=5, padx=5, pady=5, sticky="nsew")
        
        # Button layout
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3), ('C', 1, 4),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3), ('(', 2, 4),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3), (')', 3, 4),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3), ('^', 4, 4),
            ('sin', 5, 0), ('cos', 5, 1), ('tan', 5, 2), ('log', 5, 3), ('sqrt', 5, 4),
            ('π', 6, 0), ('e', 6, 1), ('(', 6, 2), (')', 6, 3), ('DEL', 6, 4)
        ]
        
        # Create and place buttons
        for (text, row, col) in buttons:
            button = ttk.Button(root, text=text, command=lambda t=text: self.button_click(t))
            button.grid(row=row, column=col, padx=2, pady=2, sticky="nsew")
        
        # Configure grid weights
        for i in range(7):
            root.grid_rowconfigure(i, weight=1)
        for i in range(5):
            root.grid_columnconfigure(i, weight=1)
    
    def button_click(self, value):
        if value == 'C':
            self.current = ""
        elif value == '=':
            try:
                # Replace special characters and functions
                expression = self.current.replace('^', '**')
                expression = expression.replace('π', str(math.pi))
                expression = expression.replace('e', str(math.e))
                expression = expression.replace('sin', 'math.sin')
                expression = expression.replace('cos', 'math.cos')
                expression = expression.replace('tan', 'math.tan')
                expression = expression.replace('log', 'math.log10')
                expression = expression.replace('sqrt', 'math.sqrt')
                
                result = eval(expression)
                self.current = str(result)
            except:
                self.current = "Error"
        elif value == 'DEL':
            self.current = self.current[:-1]
        else:
            self.current += value
        
        self.display.delete(0, tk.END)
        self.display.insert(0, self.current)

if __name__ == "__main__":
    root = tk.Tk()
    calculator = ScientificCalculator(root)
    root.mainloop() 