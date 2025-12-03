# ===================================================================== LEXER

import re

# Token Definitions
tokens = [
    ("COMMENTSINGLE", r"BTW[^\n]*", None),
    ("COMMENTMULTIPLE", r"OBTW", None),
    ("COMMENTEND", r"TLDR", None),

    ("NUMBAR", r"-?[0-9]+\.[0-9]+", "Float Literal"),
    ("NUMBR", r"-?[0-9]+", "Integer Literal"),
    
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
