# MALOLOPETS 
# CMSC 124 PROJECT SPECIFICATIONS REQUIREMENT 2

import re
import os
import tkinter as tk
from tkinter import ttk, filedialog


# github checker push pull

# loe nalagay ko na pala here ung mga nadagdag ko
# pacheck nalang din if meron pa error (di pa rin me ganon ka sure especially sa pag catch ng mga errors huhu hirap)
# pero nakakapag-print na rin siya, nakukuha values, sum of, diff of, etc.


# mga nadagdag kong functions so far:

# addsymboltable -> nagdadagdag ng variable sa symbol table
# updatesymboltable -> nag-uupdate ng existing variable
# getsymboltable -> kumukuha ng value ng variable

# expression
# chinecheck kung after ng 'i has a' ano ang instruction process niya pwede ba siyang ma-initialize, sum of, diff of, produkt of, quoshunt, mod, biggr, smallr
# nagre-return ng computed value at bagong index



# startend
# checker lang ng first at last token kung 'hai' at 'kthxbye'


# variabledeclaration
# nagha-handle ng i has a <var> itz <expr>
# nag-i-initialize variable at nag-add sa symbol table



# assignment

# nagha-handle ng <var> R <expr>
# nag-uupdate ng value sa symbol table



# visible
# nagha-handle ng visible <expr>
# nagpi-print at nag-aappend ng output



# analyze(tokens)
# main function na nagche-check ng lahat ng tokens
# tinatawag ang startend, variabledeclaration, assignment, visible, at expression functions
# nagpi-print ng symbol table, output, at errors



# ===================================================================== LEXER
# Token Definitions
tokens = [
    ("COMMENTSINGLE", r"BTW[^\n]*", None),
    ("COMMENTMULTIPLE", r"OBTW", None),
    ("COMMENTEND", r"TLDR", None),

    ("NUMBR", r"-?[0-9]+", "Integer Literal"),
    ("NUMBAR", r"-?[0-9]+\.[0-9]+", "Float Literal"),
    ("TROOF_TRUE", r"WIN", "Boolean Value (True)"),
    ("TROOF_FALSE", r"FAIL", "Boolean Value (False)"),
    ("TYPE_LITERAL", r"(NUMBR|NUMBAR|YARN|TROOF|NOOB)", "Type Literal"),

    ("HAI", r"HAI", "Code Delimiter"),
    ("KTHXBYE", r"KTHXBYE", "Code Delimiter"),

    ("WAZZUP", r"WAZZUP", "Variable List Delimiter"),
    ("BUHBYE", r"BUHBYE", "Variable List Delimiter"),
    ("I_HAS_A", r"I HAS A", "Variable Declaration"),
    ("ITZ", r"ITZ", "Variable Assignment (following I HAS A)"),
    ("R", r"R", "Assignment Keyword"),

    ("SUM_OF", r"SUM OF", "Arithmetic Operator"),
    ("DIFF_OF", r"DIFF OF", "Arithmetic Operator"),
    ("PRODUKT_OF", r"PRODUKT OF", "Arithmetic Operator"),
    ("QUOSHUNT_OF", r"QUOSHUNT OF", "Arithmetic Operator"),
    ("MOD_OF", r"MOD OF", "Arithmetic Operator"),

    ("BIGGR_OF", r"BIGGR OF", "Comparison Operator"),
    ("SMALLR_OF", r"SMALLR OF", "Comparison Operator"),
    ("BOTH_SAEM", r"BOTH SAEM", "Comparison Operator"),
    ("DIFFRINT", r"DIFFRINT", "Comparison Operator"),

    ("BOTH_OF", r"BOTH OF", "Logical Operator"),
    ("EITHER_OF", r"EITHER OF", "Logical Operator"),
    ("WON_OF", r"WON OF", "Logical Operator"),
    ("NOT", r"NOT", "Logical Operator"),
    ("ANY_OF", r"ANY OF", "Logical Operator"),
    ("ALL_OF", r"ALL OF", "Logical Operator"),

    ("SMOOSH", r"SMOOSH", "Concatenation Keyword"),

    ("MAEK", r"MAEK", "Typecasting Keyword"),
    ("A", r"A", "Typecasting Keyword"),
    ("IS_NOW_A", r"IS NOW A", "Typecasting Keyword"),

    ("VISIBLE", r"VISIBLE", "Output Keyword"),
    ("GIMMEH", r"GIMMEH", "Input Keyword"),

    ("O_RLY", r"O RLY\?", "Conditional Start Keyword"),
    ("YA_RLY", r"YA RLY", "If Branch Keyword"),
    ("MEBBE", r"MEBBE", "Else If Keyword"),
    ("NO_WAI", r"NO WAI", "Else Branch Keyword"),
    ("OIC", r"OIC", "Conditional End Keyword"),

    ("WTF", r"WTF\?", "Switch Start Keyword"),
    ("OMG", r"OMG", "Case Keyword"),
    ("OMGWTF", r"OMGWTF", "Default Case Keyword"),

    ("IM_IN_YR", r"IM IN YR", "Loop Start Keyword"),
    ("UPPIN", r"UPPIN", "Loop Increment Keyword"),
    ("NERFIN", r"NERFIN", "Loop Decrement Keyword"),
    ("YR", r"YR", "Loop Variable Keyword"),
    ("TIL", r"TIL", "Loop Condition Keyword"),
    ("WILE", r"WILE", "Loop Condition Keyword"),
    ("IM_OUTTA_YR", r"IM OUTTA YR", "Loop End Keyword"),

    ("HOW_IZ_I", r"HOW IZ I", "Function Declaration Keyword"),
    ("IF_U_SAY_SO", r"IF U SAY SO", "Function End Keyword"),
    ("GTFO", r"GTFO", "Function Return Keyword"),
    ("FOUND_YR", r"FOUND YR", "Return Statement Keyword"),
    ("I_IZ", r"I IZ", "Function Call Keyword"),
    ("MKAY", r"MKAY", "Logical Expression End Keyword"),

    ("AN", r"AN", "Multiple Parameter Separator"),

    ("IDENTIFIER", r"[A-Za-z][A-Za-z0-9_]*", "Variable Identifier"),  # ung tatlong identifier
]

token_pattern = r'''
I\s+HAS\s+A|SUM\s+OF|DIFF\s+OF|PRODUKT\s+OF|QUOSHUNT\s+OF|MOD\s+OF|
BIGGR\s+OF|SMALLR\s+OF|BOTH\s+OF|EITHER\s+OF|WON\s+OF|ANY\s+OF|ALL\s+OF|
BOTH\s+SAEM|DIFFRINT|SMOOSH|MAEK|IS\s+NOW\s+A|VISIBLE|GIMMEH|
O\s+RLY\?|YA\s+RLY|MEBBE|NO\s+WAI|OIC|WTF\?|OMG|OMGWTF|
IM\s+IN\s+YR|UPPIN|NERFIN|YR|TIL|WILE|IM\s+OUTTA\s+YR|
HOW\s+IZ\s+I|IF\s+U\s+SAY\s+SO|GTFO|FOUND\s+YR|I\s+IZ|MKAY|
WAZZUP|BUHBYE|HAI|KTHXBYE|ITZ|R|AN|WIN|FAIL|
\"[^\"]*\"|-?\d+\.\d+|-?\d+|[A-Za-z_][A-Za-z0-9_]*
'''

# Tokenizer function
def tokenize(code):
    tokenlist = []
    multiplecomment = False
    token_re = re.compile(token_pattern, re.VERBOSE)

    for lineno, line in enumerate(code.splitlines(), start=1):
        # for every line of the code read it then hiwahiwalay
        line = line.strip()
        if not line:
            continue # checker if hindi line

        if re.search(r'\bBTW\b', line): # if single comment
            line = re.split(r'\bBTW\b', line)[0].strip()

        if not line:
            continue
            
        if re.search(r'\bOBTW\b', line): # if multiple comment, excepct tldr to end
            multiplecomment = True
            continue

        if multiplecomment:
            if re.search(r'\bTLDR\b', line):
                multiplecomment = False
            continue
        
        parts = token_re.findall(line)

        # check mo per line word per word 
        for part in parts:
            if re.fullmatch(r'"[^\"]*"', part): # if matched as string hiwalay sa "" ung mismong text
                text = part.strip('"') 
                tokenlist.append({"type": "String Delimiter", "value": '"', "line": lineno})
                tokenlist.append({"type": "String Literal", "value": f"{text}", "line": lineno})
                tokenlist.append({"type": "String Delimiter", "value": '"', "line": lineno})
                continue

            matched = False # if hindi loop it 

            for name, pattern, desc in tokens:
                # "WAZZUP", r"WAZZUP", "Variable List Delimiter"),
                # ("BUHBYE", r"BUHBYE", "Variable List Delimiter"),
                # ("I_HAS_A", r"I HAS A", "Variable Declaration"),
                # ("ITZ", r"ITZ", "Variable Assignment (following I HAS A)"),
                if re.fullmatch(pattern, part):
                    if desc is not None: # case handler for comments
                        tokenlist.append({"type": desc, "value": part, "line": lineno})
                    matched = True
                    break

            # if hindi siya keyword or literal, check if valid variable identifier
            if not matched and re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", part):
                tokenlist.append({"type": "Variable Identifier", "value": part, "line": lineno})

    return tokenlist



# ===================================================================== SYMBOL TABLE

def addsymboltable(symboltable, name, value=None):
    
    # Check if the variable already exists
    exists = False

    for i in symboltable:
        if i == name:
            exists = True
            break

    if exists:
        raise Exception(f"Semantic Error: Variable '{name}' already declared.")
    
    symboltable[name] = value


def updatesymboltable(symboltable, name, value):
    
    found = False
    for i in symboltable:
        if i == name:
            found = True
            break

    if not found:
        raise Exception(f"Semantic Error: Variable '{name}' not declared.")

    symboltable[name] = value


def getsymboltable(symboltable, name):
    
    
    for i in symboltable:
        if i == name:
            return symboltable[i]
        
    return None



# ===================================================================== PARSER

def expression(tokens, i, symboltable):
   
    # I HAS A a ITZ 10
    # I HAS A b ITZ 5
    # I HAS A c ITZ SUM OF a AN b
    # I HAS A d ITZ DIFF OF a AN b
    # I HAS A j ITZ DIFF OF b AN a
    # I HAS A e ITZ PRODUKT OF a AN b
    # I HAS A f ITZ QUOSHUNT OF a AN b
    # I HAS A g ITZ MOD OF a AN b
    # I HAS A h ITZ BIGGR OF a AN b
    # I HAS A i ITZ SMALLR OF a AN b

    # once naka kita na ng i has a , next is itz, then check if may expression like sum of, diff of, etc

    # once recognize, next automatic (checker pa rin dapat) is first operand, then +2 for the next operand

    # always have ng mga checker 

    token_dict = tokens[i]
    desc = token_dict["type"]
    value = token_dict["value"]

    # assign values or variable declaration
    if desc in ["Integer Literal", "Float Literal", "Boolean Value (True)", "Boolean Value (False)", "String Literal"]:
        return value, i + 1
    
    # handles ung string delimiters
    if desc == "String Delimiter":
        # " 
        # Jeoff
        # "

        if i + 1 < len(tokens) and tokens[i + 1]["type"] == "String Literal":
            value = tokens[i + 1]["value"]
            i += 2  # skip delimiter + literal
            if i < len(tokens) and tokens[i]["type"] == "String Delimiter":
                i += 1  # skip closing delimiter
            return value, i
        else:
            raise Exception(f"Syntax Error: Expected string literal after '\"' at index {i}")

    # variable
    # Variable Declaration: I HAS A
    # Variable Identifier: b
    # Variable Assignment (following I HAS A): ITZ
    # Integer Literal: 5
    if desc == "Variable Identifier":
        value = getsymboltable(symboltable, token_dict["value"])
        return value, i + 1
      
      

    # if operation
    # Variable Declaration: I HAS A
    # Variable Identifier: c
    # Variable Assignment (following I HAS A): ITZ
    # Arithmetic Operator: SUM OF
    # Variable Identifier: a
    # Multiple Parameter Separator: AN
    # Variable Identifier: b

    if value in ["SUM OF", "DIFF OF", "PRODUKT OF", "QUOSHUNT OF", "MOD OF",
                   "BIGGR OF", "SMALLR OF"]:
        op = value
        i += 1  # punta ka na sa first variable identi

        # I HAS A c ITZ SUM OF a AN b
        # first-left operand
        left, i = expression(tokens, i, symboltable)

        # tapos kapag nasa an ka na, kunin mo na second right operand
        if i < len(tokens) and tokens[i]["value"] == "AN":
            i += 1
        else:
            raise Exception(f"Syntax Error: Missing 'AN' in operation {op}.") # kulang ng operand

        # second-left operand
        right, i = expression(tokens, i, symboltable)

        # compute value 
        try:
            if op == "SUM OF":
                value = float(left) + float(right)
            elif op == "DIFF OF":
                value = float(left) - float(right)
            elif op == "PRODUKT OF":
                value = float(left) * float(right)
            elif op == "QUOSHUNT OF":
                value = float(left) / float(right)
            elif op == "MOD OF":
                value = float(left) % float(right)
            elif op == "BIGGR OF":
                value = max(float(left), float(right))
            elif op == "SMALLR OF":
                value = min(float(left), float(right))
        except Exception as e:
            value = f"Error in operation {op}: {e}"

        return value, i

    else:
        raise Exception(f"Unsupported expression starting with {value} at index {i}")



def startend(tokens, errors):

    # making sure na ung first and last input mo sa na read mo na token is ang end ay hai and kthxbye

    if len(tokens) == 0:
        errors.append("Empty file.")
        return False
    
    if tokens[0]["value"] != "HAI":
        errors.append("Syntax Error: Missing 'HAI' at start of program.")

    if tokens[-1]["value"] != "KTHXBYE":
        errors.append("Syntax Error: Missing 'KTHXBYE' at end of program.")

    return True


def variabledeclaration(tokens, i, symboltable, errors):
    # Variable Declaration: I HAS A
    # Variable Identifier: c
    # Variable Assignment (following I HAS A): ITZ
    # Arithmetic Operator: SUM OF
    # Variable Identifier: a
    # Multiple Parameter Separator: AN
    # Variable Identifier: b

    # index ng i has a ang pinapasa
    # add to get the variable name
    # intialize wala laman value
    # then from index ng i has a, ang mangyayari is deretso na sa itz (if merong initialization)
    variablename = tokens[i + 1]["value"] 
    value = None # initialize as wala munang laman
    i += 2 

    if i < len(tokens) and tokens[i]["value"] == "ITZ":
        # if itz
        # add ka ng index, tapos doon mo malalamans a expression if nag initialize ba ng variable, nag oepration, etc ba
        i += 1 
        value, i = expression(tokens, i, symboltable)

    try:
        # if it works, add sa symbol table
        addsymboltable(symboltable, variablename, value)

    except Exception as e:
        # if no, add error sa list mo
        errors.append(str(e))

    return i


def assignment(tokens, i, symboltable, errors):

    # current index is the variable name

    variablename = tokens[i]["value"]
    i += 2 # since may r na checker na doon, sure na meron dito, contains the value

    value, i = expression(tokens, i, symboltable) #check sa expression ano ang gagawing process, value lang ba o may operation
    try:
        # if works, append
        updatesymboltable(symboltable, variablename, value)
    except Exception as e:
        # if no, append sa error list
        errors.append(str(e))
    return i


def visible(tokens, i, symboltable, errors, outputs):

    # pass mo ung index ng "VISIBILE"

    i += 1 # value ng pprint mo
    if i < len(tokens):
        # to make sure na may existing pa na kasunod
        # print then add sa output list to print later on
        value, i = expression(tokens, i, symboltable)
        outputs.append(value)
    else:
        errors.append("Syntax Error: Missing expression after VISIBLE.")

    return i


# def loop(tokens, i, symboltable, errors, outputs):


    # I HAS A temp ITZ 2
    # BTW prints 2 to 9 using TIL

    # start ng loop
    # IM IN YR print10 UPPIN YR temp TIL BOTH SAEM temp AN 10
    # VISIBLE temp
    # IM OUTTA YR print10


    # BTW at this point, temp’s value is 10, so we must reassign its initial value
    # temp R 2

    # BTW prints 2 to 9 but using WILE
    # IM IN YR print10 UPPIN YR temp WILE DIFFRINT temp AN 10
    # VISIBLE temp
    # IM OUTTA YR print10


    # start = tokens[i] # i am in yr
    # i += 1 # print10
    

    # # kapag wala na kasunod, dito nalang iccheck
    # if i >= len(tokens):
    #     errors.append("Syntax Error: Missing lop label after IM IN YR.")
    #     return i

    # if tokens[i]["type"] != "Variable Identifier": # dapat variable identifier ung kasunod
    #     errors.append(f"Syntax Error: Expected loop label at line {tokens[i]['line']}.")
    #     return i

    
    # label = tokens[i]["value"]
    # i += 1  # uppin or nerfin

    # if i >= len(tokens) or (tokens[i]["value"] != "UPPIN" and tokens[i]["value"] != "NERFIN"):
    #     errors.append(f"Syntax Error: Expected UPPIN or NERFIN at line {tokens[i-1]['line']}.")
    #     return i

    # instruction = tokens[i]["value"]
    # i += 1  # dapat may yr

    # # checker for yr
    # if i >= len(tokens) or tokens[i]["value"] != "YR":
    #     errors.append(f"Syntax Error: Expected YR after {instruction} at line {tokens[i-1]['line']}.")
    #     return i

    # i += 1  # move to loop variable
    # if i >= len(tokens):
    #     errors.append(f"Syntax Error: Missing loop variable at line {tokens[i-1]['line']}.")
    #     return i

    # loop_var = tokens[i]["value"]  # this is the variable we will increment/decrement
    # i += 1









def analyze(tokens):
    symboltable = {}
    errors = []
    outputs = []

    if not startend(tokens, errors):
        return


    i = 0
    while i < len(tokens):
        # loop ka sa lahat ng tokens mo
        token_dict = tokens[i]
        desc = token_dict["type"]
        value = token_dict["value"]

        if value == "I HAS A": 
            # if merong variable declaration
            # # I HAS A c ITZ SUM OF a AN b

            i = variabledeclaration(tokens, i, symboltable, errors)
            continue

        if desc == "Variable Identifier" and i + 1 < len(tokens) and tokens[i + 1]["value"] == "R":
            # age R 21
            # kapag variable identifier current index description, and kasunod is R 
            # pass mo ung current index which contains variable identifier then sa assignment process value

            i = assignment(tokens, i, symboltable, errors)
            continue

        if value == "VISIBLE":
            # VISIBLE c
            # if visibile ang current index token mo, proceed with the visibile
            i = visible(tokens, i, symboltable, errors, outputs)
            continue
        
        i += 1 
    
    return symboltable, outputs, errors


# def main():
#     print ("\n****************************************")
#     filename = input("Enter filename: ").strip() # enter dito ung filename testcase

#     if not os.path.exists(filename):
#         print(f"Error: {filename} not found.")
#         return


#     with open(filename, "r", encoding="utf-8") as f:
#         code = f.read()

#     result = tokenize(code)

#     outputname = os.path.join(os.path.dirname(filename), "outputps1.txt")

#     with open(outputname, "w", encoding="utf-8") as out:
#         out.write("Result:\n\n")
#         for token_dict in result:
#             out.write(f"Line {token_dict['line']} | {token_dict['type']}: {token_dict['value']}\n")

#     print(f"Output written to '{outputname}'.")

    
#     analyze(result)



# ===================================================================== MAIN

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

    # Syntax Analyzer
    symboltable, outputs, errors = analyze(tokens_list)

    # Fill Symbol Table
    for var, val in symboltable.items():
        symbol_table.insert("", tk.END, values=(var, val))

    # Display outputs in the console
    for out in outputs:
        output_text.insert(tk.END, str(out) + "\n")
    
    # If there are errors
    if errors:
        output_text.insert(tk.END, "\nErrors:\n")
        for e in errors:
            output_text.insert(tk.END, str(e) + "\n")

# Execute Button
execute_button = ttk.Button(window, text="EXECUTE", command=execute_code)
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
