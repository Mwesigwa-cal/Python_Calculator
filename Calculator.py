import tkinter
import math 

button_values = [
    ["AC", "+/-", "%", "÷"], 
    ["7", "8", "9", "×"], 
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    [".", "0", "⌫", "="],
    ["x²", "^", "x⁻¹", "√"]
]

side_symbols = ["÷", "×", "-", "+", "=", "√"]
symbols = ["AC", "+/-", "%"]
unary_ops = ["x²", "x⁻¹"]          

row_count = len(button_values) 
column_count = len(button_values[0]) 

top_color = "#FDEF21"    
color_red = "#14DB46"     
side_color = "#9B59B6"  
text_color = "white"
display_color = "#1C1C1C" 

#setting up the ca window
window = tkinter.Tk()
window.title("Calculator")
window.resizable(False, False)

frame = tkinter.Frame(window)
label = tkinter.Label(frame, text="0", font=("Arial", 45), background=display_color,
                      foreground=text_color, anchor="e", width=column_count)

label.grid(row=0, column=0, columnspan=column_count, sticky="we")

for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        button = tkinter.Button(frame, text=value, font=("Arial", 30),
                                width=column_count-1, height=1, 
                                foreground=text_color, background="Blue",
                                command=lambda value=value: button_clicked(value))
        
        if value in symbols:
            button.config(foreground=text_color, background=top_color)
        elif value in side_symbols:
            button.config(foreground=text_color, background=color_red)
        
        button.grid(row=row+1, column=column)

frame.pack()

A = "0"
operator = None
B = None

def clear_all():
    global A, B, operator
    A = "0"
    operator = None
    B = None

def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)

def text_control(text):
    text1 = float(text)
    if math.isinf(text1) or math.isnan(text1):
        return "Error"
    exponent = int(math.floor(math.log10(abs(text1))))
    if (abs(exponent) <= 99):
        if len(text) >= 9: 
            if float(text1) >0:           
                text = f"{text1:.4e}"
            if float(text1) <= 0:
                text = f"{text1:.3e}"
    else:
        text = "Error"
    
    return str(text)

def button_clicked(value):
    global side_symbols, symbols, label, A, B, operator

    if label["text"] == "Error":
        if value == "AC":
            clear_all()
            label["text"] = "0"
        else:
            return

    
    if value == "⌫":                       
            current = label["text"]
            if len(current) > 1:
                label["text"] = current[:-1]
            else:
                label["text"] = "0"
    
    if value in side_symbols:
        if value == "=":
            if A is not None and operator is not None:
                B = label["text"]
                numA = float(A)
                numB = float(B)

                if operator == "+":
                    number = remove_zero_decimal(numA + numB)
                    label["text"] = text_control(number)
                elif operator == "-":
                    number = remove_zero_decimal(numA - numB)
                    label["text"] = text_control(number)
                elif operator == "×":
                    number = remove_zero_decimal(numA * numB)
                    label["text"] = text_control(number)
                elif operator == "÷":
                    number = remove_zero_decimal(numA / numB)
                    label["text"] = text_control(number)
                elif operator == "^":
                    number = remove_zero_decimal( math.pow(numA, numB) )
                    label["text"] = text_control(number)
                
                clear_all()

        elif value == "√":
            number = remove_zero_decimal( math.sqrt(float(label["text"])) )
            label["text"] = text_control(number)
        
        elif value in "+-×÷":
            if operator is None:
                A = label["text"]
                label["text"] = "0"
                B = "0"
            
            operator = value        

    elif value in symbols:
        if value == "AC":
            clear_all()
            label["text"] = "0"

        elif value == "+/-":
            result = float(label["text"]) * -1
            number = remove_zero_decimal(result)
            label["text"] = text_control(number)

        elif value == "%":
            result = float(label["text"]) / 100
            number = remove_zero_decimal(result)
            label["text"] = text_control(number)
      

    elif value in unary_ops:                       
        
        num = float(label["text"])
        if value == "x²":
            number = remove_zero_decimal(num ** 2)
            label["text"] = text_control(number)
        elif value == "x⁻¹":
            number = remove_zero_decimal(1/num)
            label["text"] = text_control(number)

    elif value == "^":
        if operator is None:
            A = label["text"]
            label["text"] = "0"
            B = "0"
        operator = value

    else:
        if value == ".":
            if value not in label["text"]:
                label["text"] += value

        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value #replace 0
            else:
                label["text"] += value #append

#To center the window
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop()