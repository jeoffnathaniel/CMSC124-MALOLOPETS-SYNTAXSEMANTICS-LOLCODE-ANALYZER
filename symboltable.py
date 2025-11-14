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