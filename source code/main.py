# ===================================================================== MAIN
import tkinter as tk
from tkinter import ttk, filedialog, simpledialog
from lexer import tokenize
from parser import analyze
import threading

def input_window(varname):
    # Create a custom top-level dialog window
    dialog = tk.Toplevel(window)
    dialog.title("Enter Input")
    dialog.geometry("300x150")
    dialog.configure(bg="#2d4831")

    # Always on top
    dialog.attributes("-topmost", True)

    # Prevent clicking outside
    dialog.grab_set()

    # Center the window on top of the main window
    dialog_x = window.winfo_rootx() + window.winfo_width()//2 - 150
    dialog_y = window.winfo_rooty() + window.winfo_height()//2 - 75
    dialog.geometry(f"+{dialog_x}+{dialog_y}")

    label = tk.Label(dialog, text=f"Enter value for {varname}:", bg="#2d4831", fg="white")
    label.pack(pady=10)

    entry = tk.Entry(dialog)
    entry.pack(pady=5)
    entry.focus()  # put typing cursor automatically

    user_value = {"result": None}

    def submit():
        user_value["result"] = entry.get()
        dialog.destroy()

    button = tk.Button(dialog, text="Submit", command=submit)
    button.pack(pady=5)

    dialog.wait_window()

    # handler for none
    if user_value["result"] is None:
        safe_text = ""
    else:
        safe_text = str(user_value["result"])

    
    def insert_after_dialog():
        output_text.insert(tk.END, safe_text + "\n")

    window.after(0, insert_after_dialog)

    return safe_text

def output_window(text):
    def insert_text():
        output_text.insert(tk.END, str(text) + "\n")
    window.after(0, insert_text)

# GUI Stuff dito ko lang nilagay for now
# Create Window
window = tk.Tk()
window.title("MALOLOPETS Interpreter")
window.geometry("1100x700")
window.configure(bg="#2d4831")

# Window
window.rowconfigure(1, weight=3)  # Top panels row
window.rowconfigure(3, weight=2)  # Console row
window.columnconfigure(0, weight=1)  # Single column

# Top Panels (Text, Lexeme, Symbol Windows)
top_panels = ttk.Frame(window)
top_panels.grid(row=1, column=0, sticky="nsew")
top_panels.columnconfigure(0, weight=1)  # Text Editor
top_panels.columnconfigure(1, weight=1)  # Lexeme table
top_panels.columnconfigure(2, weight=1)  # Symbol table
top_panels.rowconfigure(0, weight=1)

# This function opens file (ilalagay ko muna mga functions dito sa gui)
def open_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("LOL Files", "*.lol")]
    )
    
    if file_path:
        try:
            with open(file_path, "r") as f:
                content = f.read()
            
            # Replace all text in the editor
            code_text.delete("1.0", tk.END)
            code_text.insert(tk.END, content)
        except:
            pass

# File Explorer
top_frame = ttk.Frame(window, padding=3)
top_frame.grid(row=0, column=0, sticky="ew")
file_label = ttk.Button(top_frame, text="Open File", command=open_file)
file_label.pack(side="left", padx=5)

# Text Editor
editor_frame = ttk.Frame(top_panels, padding=5)
editor_frame.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)
editor_frame.rowconfigure(0, weight=1)
editor_frame.columnconfigure(0, weight=1)
code_text = tk.Text(editor_frame, wrap="word", font=("Consolas", 11))
code_text.grid(row=0, column=0, sticky="nsew")

# Create table function
def create_section(parent, title, columns):
    frame = ttk.Frame(parent, padding=5)
    label = ttk.Label(frame, text=title)
    label.pack(anchor="n")
    table = ttk.Treeview(frame, columns=columns, show="headings")
    for col in columns:
        table.heading(col, text=col)
        table.column(col, width=150)
    table.pack(fill="both", expand=True)

    return frame, table

# Lexeme Table
lexeme_frame, lexeme_table = create_section(
    top_panels, "Lexemes", ("Lexeme", "Classification")
)
lexeme_frame.grid(row=0, column=1, sticky="nsew", padx=2, pady=2)
lexeme_frame.rowconfigure(0, weight=1)
lexeme_frame.columnconfigure(0, weight=1)

# Symbol Table
symbol_frame, symbol_table = create_section(
    top_panels, "Symbol Table", ("Identifier", "Value")
)
symbol_frame.grid(row=0, column=2, sticky="nsew", padx=2, pady=2)
symbol_frame.rowconfigure(0, weight=1)
symbol_frame.columnconfigure(0, weight=1)


# Function for executing the code 
def execute_code():
    # Clear console and tables
    output_text.delete("1.0", tk.END)
    lexeme_table.delete(*lexeme_table.get_children())
    symbol_table.delete(*symbol_table.get_children())
    
    # Get the code in the editor
    code = code_text.get("1.0", tk.END).strip()

    # Lexical Analyzer
    tokens_list = tokenize(code)

    # Fill lexeme table
    for token in tokens_list:
        lexeme_table.insert("", tk.END, values=(token["value"], token["type"]))

    # Syntax/Semantic Analyzer
    symboltable = analyze(tokens_list, input_window, output_window)

    # Fill Symbol Table
    for var, val in symboltable.items():
        symbol_table.insert("", tk.END, values=(var, val))


def execute_code_thread():
    threading.Thread(target=execute_code).start()

# Execute Button
execute_button = ttk.Button(window, text="EXECUTE", command=execute_code_thread)
execute_button.grid(row=2, column=0, sticky="ew", padx=5, pady=5)

# Console
output_frame = ttk.Frame(window, padding=5)
output_frame.grid(row=3, column=0, sticky="nsew", padx=5, pady=5)
output_frame.rowconfigure(0, weight=1)
output_frame.columnconfigure(0, weight=1)

output_text = tk.Text(output_frame, wrap="word", font=("Consolas", 11))
output_text.grid(row=0, column=0, sticky="nsew")

# Run GUI
window.mainloop()
