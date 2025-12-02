# ===================================================================== PARSER

from symboltable import addsymboltable, updatesymboltable, getsymboltable
from lexer import tokenize
# KULANG 
# FUNCTION BOTH SAEM DIFFRNT
# FUNCTION HIWALAY BOOLEAN
# BOOLEAN FALSE VS Y -> DAPAT MARECORGNIZE UNG FALSE VS Y (NOT UNG Y LANG)


# COMMON ISSUES:
# BASAHIN MABUTI SPECS 
# FALLGROUP -> KAPAG WALANG BREAK
# FUNCTION RETURN AND SCOPING NUNG VARIABLE -> KASI UNG VARIABLE PEDE SIYANG SA IT IMPLICIT VARIABLE, DALAWANG IT FROM SYMBOL TABLE
def normalizetroof(val):
    


    if val is True or val == 1:
        return "WIN"
    if val is False or val == 0:
        return "FAIL"

    
    
    if val == "WIN":
        return "WIN"
    if val == "FAIL":
        return "FAIL"
    

    s = str(val)

    if s == "":
        return "FAIL"
    

    if s != "WIN" and s != "FAIL":
        return "WIN"
    
    if isnumbr(s) or isnumbar(s):
        num = float(s)
        if num == 0:
            return "FAIL"
        else:
            return "WIN"
        
    
    
    
    return "FAIL"


# Expression Utility Function Logic
def expression(tokens, i, symboltable, output_callback):
    # Possible Options
    # I HAS A a ITZ 10
    # I HAS A b ITZ "seventeen"
    # I HAS A c ITZ SUM OF a AN b

    # We check what kind of token this is
    currenttoken = tokens[i]
    desc = currenttoken["type"]
    value = currenttoken["value"]

    # If literal, just assign to variable 
    if desc in ["Integer Literal", "Float Literal", "Boolean Value (True)", "Boolean Value (False)"]:
        # I HAS A x ITZ 10
        # I HAS A x ITZ WIN
        return value, i + 1
    
    # If String Literal, handle the delimiters appropriately
    if desc == "String Delimiter":
        # I HAS A x ITZ "Jeoff"
        # " 
        # Jeoff
        # "

        if tokens[i + 1]["type"] == "String Literal":
            value = tokens[i + 1]["value"]
            i += 3
            return value, i

    # If referencing to another variable
    if desc == "Variable Identifier":
        # I HAS A x ITZ var
        value = getsymboltable(symboltable, currenttoken["value"])

        if value is None:
            output_callback(f"Semantic Error (line {tokens[i]['line']}): {currenttoken['value']} is not declared.")
            return value, -1
        
        return value, i + 1
      
    # If it is an operator, check operands
    # Variable Declaration: I HAS A
    # Variable Identifier: c
    # Variable Assignment (following I HAS A): ITZ
    # Arithmetic Operator: SUM OF
    # Variable Identifier: a
    # Multiple Parameter Separator: AN
    # Variable Identifier: b


    if value == "SMOOSH":
        i = i + 1
        left, i = expression(tokens, i, symboltable, output_callback)
        result = str(left)

        while i < len(tokens) and tokens[i]["value"] == "AN":
            i = i + 1
            right, i = expression(tokens, i, symboltable, output_callback)
            result = result + str(right)

        return result, i
    

    if value in ["SUM OF", "DIFF OF", "PRODUKT OF", "QUOSHUNT OF", "MOD OF",
                   "BIGGR OF", "SMALLR OF" , "SMOOSH"]:
        op = value
        i += 1  # Move to first operand

        # I HAS A c ITZ SUM OF a AN b
        # first-left operand
        left, i = expression(tokens, i, symboltable, output_callback)

        
        leftstr = str(left)

        digits = ["0","1","2","3","4","5","6","7","8","9"]


        if leftstr == "WIN":
            leftstr = "1"
        elif leftstr == "FAIL":
            leftstr = "0"


        leftint = True
        leftfloat = True
        leftpointcount = 0

        index = 0
        while index < len(leftstr):
            ch = leftstr[index]

            if ch == ".":
                leftpointcount = leftpointcount + 1
                if leftpointcount > 1:
                    leftfloat = False
                leftint = False

            elif ch == "-":
                if index != 0:
                    leftint = False
                    leftfloat = False

            elif ch not in digits:
                leftint = False
                leftfloat = False

            index = index + 1

        if leftfloat and leftpointcount == 1:
            resultnum = float(leftstr)
        elif leftint and leftpointcount == 0:
            resultnum = int(leftstr)
        else:
            output_callback("Semantic Error: Non-numeric value used in arithmetic operation (first operand).")
            return None, -1
        


        # if tokens[i]["value"] == "AN":
        #     i += 1
        # else:
        #     output_callback(f"Syntax Error (line {tokens[i]['line']}): Missing 'AN' in operation {op}")
        #     return None, -1
        
        # right, i = expression(tokens, i, symboltable, output_callback)



        if i >= len(tokens) or tokens[i]["value"] != "AN":
            output_callback("Syntax Error: Missing 'AN' between operands in arithmetic operation.")
            return None, -1

        # process AN <operand> loop
        while i < len(tokens) and tokens[i]["value"] == "AN":

            i = i + 1  # skip AN

            right, i = expression(tokens, i, symboltable, output_callback)
            rightstr = str(right)




            if rightstr == "WIN":
                rightstr = "1"
            elif rightstr == "FAIL":
                rightstr = "0"


            rightint = True
            rightfloat = True
            rightpointcount = 0

            index = 0
            while index < len(rightstr):
                ch = rightstr[index]

                if ch == ".":
                    rightpointcount = rightpointcount + 1
                    if rightpointcount > 1:
                        rightfloat = False
                    rightint = False

                elif ch == "-":
                    if index != 0:
                        rightint = False
                        rightfloat = False

                elif ch not in digits:
                    rightint = False
                    rightfloat = False

                index = index + 1

            if rightfloat and rightpointcount == 1:
                rightnum = float(rightstr)
            elif rightint and rightpointcount == 0:
                rightnum = int(rightstr)
            else:
                output_callback("Semantic Error: Non-numeric value used in arithmetic operation (operand).")
                return None, -1

            # Perform operation on resultnum
            if op == "SUM OF":
                resultnum = resultnum + rightnum
            elif op == "DIFF OF":
                resultnum = resultnum - rightnum
            elif op == "PRODUKT OF":
                resultnum = resultnum * rightnum
            elif op == "QUOSHUNT OF":
                resultnum = resultnum / rightnum
            elif op == "MOD OF":
                resultnum = resultnum % rightnum
            elif op == "BIGGR OF":
                if rightnum > resultnum:
                    resultnum = rightnum
            elif op == "SMALLR OF":
                if rightnum < resultnum:
                    resultnum = rightnum

                   
            resultstr = str(resultnum)
            isfloat = False
            index = 0

            
            while index < len(resultstr):
                if resultstr[index] == ".":
                    isfloat = True
                    break
                index = index + 1

            if isfloat:
                return resultnum, i
            else:
                return int(resultnum), i





        # if op == "SUM OF":
        #     value = float(left) + float(right)
        # elif op == "DIFF OF":
        #     value = float(left) - float(right)
        # elif op == "PRODUKT OF":
        #     value = float(left) * float(right)
        # elif op == "QUOSHUNT OF":
        #     value = float(left) / float(right)
        # elif op == "MOD OF":
        #     value = float(left) % float(right)
        # elif op == "BIGGR OF":
        #     value = max(float(left), float(right))
        # elif op == "SMALLR OF":
        #     value = min(float(left), float(right))



        # ===================================


        # =========== !!! BROKEN !!! =============
        # print(f"Before typecast L: {left}")
        # left = None if op == "SMOOSH" else typecast(left)
        # print(f"After typecast L: {left}")

        

        # =========== !!! BROKEN !!! =============
        # if op != "SMOOSH" and (i >= len(tokens) or tokens[i]["value"] != "AN"):
        #     output_callback(f"Syntax Error (line {tokens[i]['line']}): Missing 'AN' in operation {op}.")
        #     return None, -1

        # operands = [left]
        # # tapos kapag nasa an ka na, kunin mo na second right operand
        # while i < len(tokens) and tokens[i]["value"] == "AN":
        #     i += 1
        #     right, i = expression(tokens, i, symboltable, output_callback)
        #     print(f"Before typecast R: {right}")
        #     operands.append(typecast(right))
        #     print(f"After typecast R: " + typecast(right))

        # value = operands[0]
        # for operand in operands[1:]:
        #     if op == "SUM OF":
        #         value = value + operand
        #     elif op == "DIFF OF":
        #         value = value - operand
        #     elif op == "PRODUKT OF":
        #         value = value * operand
        #     elif op == "QUOSHUNT OF":
        #         value = value / operand
        #     elif op == "MOD OF":
        #         value = value % operand
        #     elif op == "BIGGR OF":
        #         value = max(value, operand)
        #     elif op == "SMALLR OF":
        #         value = min(value, operand)

        # if all(isnumbr(op) for op in operands):
        #     value = int(value)
        # else:
        #     value = float(value)

        return value, i


    # \
    #  operators
    # super mali ng outputs nakakainis :((((( HAY CMSC 124
    if value in ["BOTH OF", "EITHER OF", "WON OF", "NOT", "ALL OF", "ANY OF"]:
        op = value
        i += 1  # move to next token



        if op == "ALL OF" or op == "ANY OF":
            if tokens[i]["value"] in ["ALL OF", "ANY OF"]:
                output_callback("Syntax Error: Nested ALL OF/ANY OF not allowed.")
                return None, -1
                
        if op == "NOT":
            
            val, i = expression(tokens, i, symboltable, output_callback)
            val = normalizetroof(val)

            result = "FAIL" if val == "WIN" else "WIN"

            return result, i

        # ERRRROR
        # dapat tama na to eh kasi kinicall na nung normalizetroof
        # pero mali pa rin ung pag return
        elif op in ["BOTH OF", "EITHER OF", "WON OF"]:
    
            left, i = expression(tokens, i, symboltable, output_callback)
            left = normalizetroof(left)

            if i >= len(tokens) or tokens[i]["value"] != "AN":
                raise Exception(f"Syntax Error: Missing 'AN' in {op}.")

            i += 1  # skip AN

            right, i = expression(tokens, i, symboltable, output_callback)
            right = normalizetroof(right)

            leftval = left == "WIN"
            rightval = right == "WIN"

            if op == "BOTH OF":
                if leftval and rightval:
                    result = "WIN"
                else:
                    result = "FAIL"

            elif op == "EITHER OF":
                if leftval or rightval:
                    result = "WIN"
                else:
                    result = "FAIL"

            elif op == "WON OF":
                if leftval != rightval:
                    result = "WIN"
                else:
                    result = "FAIL"

            return result, i


        elif op in ["ALL OF", "ANY OF"]:
            
            
            # multiple ops until mag mkay
            vals = []
            while i < len(tokens) and tokens[i]["value"] != "MKAY":
                val, i = expression(tokens, i, symboltable, output_callback)
                val = normalizetroof(val)
                vals.append(val)
                
                if i < len(tokens) and tokens[i]["value"] == "AN":
                    i += 1  # skip an




            if op == "ALL OF":
                result = "WIN"
                for v in vals:
                    if v not in ["WIN", True, 1]:
                        result = "FAIL"
                        break

            elif op == "ANY OF":
                result = "FAIL"
                for v in vals:
                    if normalizetroof(v) == "WIN":
                        result = "WIN"
                        break

            i += 1  # skip mkay
            return result, i


    elif value == "MAEK":
        i += 1
        # next token is expression to cast
        val, i = expression(tokens, i, symboltable, output_callback)
        
        # next token should be AS <type>
        if i + 1 < len(tokens):
            if tokens[i]["value"] == "AS":
                target_type = tokens[i + 1]["value"]
                val = typecast(val, target=target_type, explicit=True)
                i += 2
            else:
                target_type = tokens[i]["value"]
                val = typecast(val, target=target_type, explicit=True)
                i += 1
        else:
            output_callback(f"Syntax Error (line {tokens[i]['line']}): Missing type after MAEK")
            return None, -1
        
        return val, i

    # Comparison Operator Logic 
    elif value in ["BOTH SAEM", "DIFFRINT", "BIGGR OF", "SMALLR OF"]:
        op = value
        i += 1
        
        # Left Operand
        left, i = expression(tokens, i, symboltable, output_callback)

        # Require AN between operands
        if tokens[i]["value"] != "AN":
            output_callback(f"Syntax Erorr (line {tokens[i]['line']}): Missing 'AN' in {op}.")
            return None, -1
        i += 1

        # Right Operand
        right, i = expression(tokens, i, symboltable, output_callback)
       
        # Apply Operator
        # if op == "BOTH SAEM":
        #     return (left == right), i
        
        # if op == "DIFFRINT":
        #     return (left != right), i


        if op == "BOTH SAEM":
            return "WIN" if left == right else "FAIL", i

        if op == "DIFFRINT":
            return "WIN" if left != right else "FAIL", i

                
        # ======== !!! IMPORTANT !!! ==========
        # There is no automatic typecasting in comparison operator, (numbr stays numbr)
        try:
            left_num = left if isnumbr(left) or isnumbar(left) else None
            right_num = right if isnumbr(right) or isnumbar(right) else None
        except:
            left_num, right_num = None, None
        
        # BIGGR OF 
        if op == "BIGGR OF":
            if left_num is None or right_num is None:
                output_callback(f"Semantic Error (line {tokens[i]['line']}): BIGGR OF requires numeric operands.")
                return None, -1
            return max(left_num, right_num), i

        # SMALLR OF
        if op == "SMALLR OF":
            if left_num is None or right_num is None:
                output_callback(f"Semantic Error (line {tokens[i]['line']}): SMALLR OF requires numeric operands.")
                return None, -1
            return min(left_num, right_num), i
        

    else:
        raise Exception(f"Unsupported expression starting with {value} at index {i}")


# Function to check HAI and KTHXBYE in code
def startend(tokens, output_callback):

    if len(tokens) == 0:
        return -1
    
    if tokens[0]["value"] != "HAI":
        output_callback("Syntax Error: Missing 'HAI' at start of program.")
        return -1

    if tokens[-1]["value"] != "KTHXBYE":
        output_callback("Syntax Error: Missing 'KTHXBYE' at end of program.")
        return -1

    return True

# VARIABLES: "I HAS A" Function
def variabledeclaration(tokens, i, symboltable, output_callback):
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

    # Check the variable identifier
    i += 1
    currenttoken = tokens[i]
    desc = currenttoken["type"]
    name = currenttoken["value"]

    # First, we check if there is a variable after the keyword
    if(desc != "Variable Identifier"):
        output_callback(f"Syntax Error (line {tokens[i]['line']}): Missing variable.")
        return -1

    variable_name = name
    variable_value = "NOOB" # initialize as wala munang laman
    
    # Check if there is ITZ keyword
    if tokens[i + 1]["value"] == "ITZ":
        # Use Expression function to determine if its a literal or expression
        i += 2
        variable_value, i = expression(tokens, i, symboltable, output_callback)

        if(i < 0):
            return -1

    # Check validity
    valid = addsymboltable(symboltable, variable_name, variable_value)

    if valid:
        return i
    else:
        output_callback(f"Semantic Error (line {tokens[i]['line']}): {variable_name} is already declared.")
        return -1


def assignment(tokens, i, symboltable,errors, output_callback):

    # current index is the variable name

    variablename = tokens[i]["value"]
    i += 2 # since may r na characterecker na doon, sure na meron dito, contains the value

    value, i = expression(tokens, i, symboltable, output_callback) #charactereck sa expression ano ang gagawing process, value lang ba o may operation
    try:
        # if works, append
        updatesymboltable(symboltable, variablename, value)
    except Exception as e:
        # if no, append sa error list
        errors.append(str(e))
    return i

# (DONE) VISIBLE Function
def visible(tokens, i, symboltable, output_callback):
    i += 1  # skip the VISIBLE token
    result = ""

    # Check if there is an expression after keyword
    if i >= len(tokens) or tokens[i]["value"] in ["\n", "KTHXBYE"]:
        output_callback(f"Syntax Error (line {tokens[i]['line']}): Missing exp after VISIBLE.")
        return -1

    while i < len(tokens) and tokens[i]["value"] != "\n":
        try:
            value, i = expression(tokens, i, symboltable, output_callback)

            s = str(value)

            if s.startswith("WIN"):
                s = "WIN"
            elif s.startswith("FAIL"):
                s = "FAIL"



            if s == "True":
                s = "WIN"
            elif s == "False":
                s = "FAIL"

            result = result + s
      
        except Exception as e:
            break

    output_callback(result)

    return i




# # things to consider in loop: infinite, inv (???), function loop(???)
def loop(tokens, i, symboltable, errors, output_callback, input_callback=None):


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



    start = tokens[i] # i am in yr
    i += 1 # print10
    

    # kapag wala na kasunod, dito nalang iccharactereck
    if i >= len(tokens):
        errors.append("Syntax Error: Missing lop label after IM IN YR.")
        return i

    if tokens[i]["type"] != "Variable Identifier": # dapat variable identifier ung kasunod
        errors.append(f"Syntax Error: Expected loop label at line {tokens[i]['line']}.")
        return i

    
    label = tokens[i]["value"] # print10


    i += 1  # uppin or nerfin

    if i >= len(tokens) or (tokens[i]["value"] != "UPPIN" and tokens[i]["value"] != "NERFIN"):
        errors.append(f"Syntax Error: Expected UPPIN or NERFIN at line {tokens[i-1]['line']}.")
        return i

    uppinnerfin = tokens[i]["value"] 
    # uppin increment
    # nerfin decrement

    i += 1  # dapat may yr

    # characterecker for yr
    if i >= len(tokens) or tokens[i]["value"] != "YR":
        errors.append(f"Syntax Error: Expected YR after {uppinnerfin} at line {tokens[i-1]['line']}.")
        return i

    i += 1  # move to loop variable TEMP

    if i >= len(tokens):
        errors.append(f"Syntax Error: Missing loop variable at line {tokens[i-1]['line']}.")
        return i

    incdecvar = tokens[i]["value"]  # this is the variable we will increment/decrement
    i += 1 # TIL WILE


    # IM IN YR print10 UPPIN YR temp WILE DIFFRINT temp AN 10
    # VISIBLE temp
    # IM OUTTA YR print10

    # expected na here dapat TIL WILE


    if i >= len(tokens) or (tokens[i]["value"] != "TIL" and tokens[i]["value"] != "WILE"):
        errors.append(f"Syntax Error: Expected TIL or WILE at line {tokens[i-1]['line']}.")
        return i

    wiletile = tokens[i]["value"] # wile or til

    # The TIL <expression> clause will repeat the loop as long as <expression> is FAIL.
    # The WILE <expression> clause will repeat the loop as long as <expression> returns WIN.


    i += 1 # ang laman na is : DIFFRNT OR SAME

    if i >= len(tokens) or (tokens[i]["value"] != "BOTH SAEM" and tokens[i]["value"] != "DIFFRINT"):
        errors.append(f"Syntax Error: Expected BOTH SAEM or DIFFRINT at line {tokens[i-1]['line']}.")
        return i
    
    diffsaem = tokens[i]["value"]


    # temp AN 10
    # VISIBLE temp
    # IM OUTTA YR print10

    i += 1 # temp ulit

    conditionvariable = tokens[i]

    if conditionvariable["type"] != "Variable Identifier":
        errors.append(f"Syntax Error: Expected loop variable at line {conditionvariable['line']}.")
        return i

    conditionvariablevalue = conditionvariable["value"]  # string name of loop variable
    i += 1 # expected an here
    # AN NA DAPAT SICNCE NAG I += 1 NA

    if i >= len(tokens) or tokens[i]["value"] != "AN":
        errors.append(f"Syntax Error: Expected 'AN' at line {tokens[i]['line']}.")
        return i
    

    i += 1  # variable laman na kapag both saem or diffrint na 

    # comparevalue = tokens[i]["value"]
    # comparetype = tokens[i]["type"]

    # if comparevalue


    # pinalitan ko ng name kasi parehas siya pala ng naming sa comapretype sa taas na diffrnt and bothsaem

    # temp AN 10
    
    
    
    afterAn = tokens[i]
    afterantype = afterAn["type"]
    afterAnvalue = afterAn["value"]

    if afterantype == "Integer Literal" or afterantype == "Float Literal":
        compareliteral = float(afterAnvalue)

    elif afterantype == "Variable Identifier":
        comparevariable = afterAnvalue

    else:
        errors.append(f"Syntax Error: Invalid loop end value at line {afterAn['line']}.")
        return i

        
    i+= 1
    
    # VISIBLE temp
    # IM OUTTA YR print10


    # as of the moment variables

    # start                   i am in yr
    # label                   for loop label (print10)
    # uppinnerfin            uppin/nerfin
    #                         yr
    # incdecvar            temp loop variable (iniincrement dinedecrement)
    # wiletile               tilwile
    # diffsaem             expr diffrnt or bothsaem
    # conditionvariable       temp (kinocompare)
    

    # loob loop start na
    # <print> | <assignment> | <input> | <conditional> |
    # <switcharacter_case> | <loop> | <declaration_block> |
    # <function_def>

    insidestart = i # unang instruction sa loob ng for loop

    # IM IN YR print10 UPPIN YR temp WILE DIFFRINT temp AN 10
    # VISIBLE temp
    # IM OUTTA YR print10

    insideend = None
    for j in range(len(tokens)-1):
        if tokens[j]["value"] == "IM OUTTA YR" and tokens [j+1]["value"] == label and j + 1 < len(tokens):
            insideend = j # ito na ung index na kung saan matatapos ung im outta yr mo / for loop
            break
    
    if insideend is None:
        errors.append(f"Syntax Error: Missing 'IM OUTTA YR {label}' for loop starting at line  {tokens[insidestart]['line']}.")
        return i

    # nasa unang instructions or insidestart pa rin tayong index

    # ngayon dapat ang goal is mi



      # <print> | <assignment> | <input> | <conditional> |
    # <switcharacter_case> | <loop> | <declaration_block> |
    # <function_def>


    # start                   i am in yr
    # label                   for loop label (print10)
    # uppinnerfin            uppin/nerfin
    #                         yr
    # incdecvar            temp loop variable (iniincrement dinedecrement)
    # wiletile               tilwile
    # diffsaem             expr diffrnt or bothsaem
    # conditionvariablevalue       temp (kinocompare)

    while True:

        found = False
        for name in symboltable:
            if name == conditionvariablevalue:
                currentvalue = symboltable[name]
                found = True

        if not found:
            errors.append(f"Error: Loop condition variable '{conditionvariablevalue}' not found.")
            break


        

        # variabletemp = temp
        # valuetmep = 10
        # temp an 10

        
        # if compareliteral is not None:
        #     comparevalue = compareliteral

        # elif comparevariable is not None:
        #     foundcompare = False

        #     for name in symboltable:
        #         if name == comparevariable:
        #             comparevalue = symboltable[name]
        #             foundcompare = True

        #     if not foundcompare:
        #         errors.append(f"Error: Loop compare variable '{comparevariable}' not found.")
        #         break

        # else:
        #     errors.append("Error: Invalid loop compare configuration.")
        #     break


        
        comparevalue = None
        
        try:
            if afterantype in ["Integer Literal", "Float Literal"]:
                comparevalue = float(afterAnvalue)
            elif afterantype == "Variable Identifier":
                comparevalue = float(getsymboltable(symboltable, afterAnvalue))
            else:
                raise ValueError("Invalid compare value type")
        except Exception:
            errors.append(f"Error: Loop compare variable/value '{afterAnvalue}' not found or not numeric.")
            break


        # if afterAn["value"] in ["SUM OF", "DIFF OF", "PRODUKT OF", "QUOSHUNT OF", "MOD OF","BIGGR OF", "SMALLR OF"]:
        #     comparevalueresult, nextindex = expression(tokens, i, symboltable, output_callback)
        #     comparevalue = comparevalueresult
        #     i = nextindex


        # else:
        #     errors.append(f"Error: Invalid loop compare configuration at line {afterAn['line']}.")
        #     break

        
        # condition = comparelogic(diffsaem, currentvalue, comparevalue)

        
        # if wiletile == "TIL":
        #     # kapag til gawin hanggat mali
        #     # kapag wile gawin hangagt tama
        #     doit = not correct
        # else:
        #     doit = correct

    


        # doit = condition if wiletile == "WILE" else not condition


        condition = comparelogic(diffsaem, currentvalue, comparevalue)
        troof = normalizetroof(condition)

        if wiletile == "WILE":
            if troof == "WIN":
                doit = True
            else:
                doit = False
        else:  # TIL
            if troof == "FAIL":
                doit = True
            else:
                doit = False




        if not doit:
            break


        # insidestart
        # insideend
        indexforstart = insidestart # ito ung index mo na gagalawin and papangcharactereck ano ang gagawin na instructions

        indexforstart = insidestart
        while indexforstart < insideend:
            currenttype = tokens[indexforstart]["type"]
            currentvalue = tokens[indexforstart]["value"]



      # <print> | <assignment> | <input> | <conditional> |
    # <switcharacter_case> | <loop> |  |
    # <function_def>

    
            if currentvalue == "I HAS A":
                indexforstart = variabledeclaration(tokens,indexforstart, symboltable, errors)
                continue


                
      # <print> | | <input> | <conditional> |
    # <switcharacter_case> | <loop> |  |
    # <function_def>


            if currenttype == "Variable Identifier":
                if tokens[indexforstart+1]["value"] == "R":
                # dapat meron talaga
                    indexforstart = assignment(tokens, indexforstart,symboltable, errors,output_callback )
                    continue
            


                
      # | | <input> | <conditional> |
    # <switcharacter_case> | <loop> |  |
    # <function_def>

            if currentvalue == "VISIBLE":
                indexforstart = visible(tokens, indexforstart, symboltable, output_callback)
                continue



            if currentvalue == "GTFO":
                # exit loop immediately
                return insideend + 2

            indexforstart = indexforstart + 1

                
      # | | <input> | <conditional> |
    # <switcharacter_case> | <loop> |  |
    # <function_def>
        # list ng mga wala pa

    # incdecvar

        found = False
        for name in symboltable:
            if name == incdecvar:
                currentvalue = symboltable[name]
                found = True

        if not found:
            errors.append(f"Error: Loop variable '{incdecvar}' not found.")
            break



        # need na dapat number, pag hindi error
        try:
            iterationnum = float(currentvalue)
        except:
            errors.append(f"Error: Loop variable '{incdecvar}' is not numeric.")
            break


        iterationnum = int(currentvalue)
        if uppinnerfin == "UPPIN":
            iterationnum = iterationnum + 1
        else:
            iterationnum = iterationnum - 1


        try:
            updatesymboltable(symboltable, incdecvar, iterationnum)
        except Exception as e:
            errors.append(str(e))
            break




        # tapos na inside statement here na gawa na

     # IM OUTTA YR temp10

    i = insideend + 1 + 1

    return i

# (DONE) User Input Function: GIMMEH 
def gimmeh_input(tokens, i, symboltable, output_callback, input_callback):

    # currently, i = GIMMEH

    i += 1 # i must be the variable

    # First, we check if there is a variable after the keyword
    if(tokens[i]["type"] != "Variable Identifier"):
        output_callback(f"Syntax Error (line {tokens[i]['line']}): Missing variable.")
        return -1
    
    # If it is variable, then check if it exists
    varname = tokens[i]["value"]

    temp = getsymboltable(symboltable, varname)
    if temp is None:
        output_callback(f"Semantic Error (line {tokens[i]['line']}): {varname} is not declared.")
        return -1

    # Call the input window from Tkinter
    user_input = input_callback(varname)
    
    # Store in the symboltable    
    symboltable[varname] = str(user_input)  

    return i





def isnoob(val):
    s = str(val)

    # print ("s: " + s)
    # print ("val: " + val)
    if val is None or s == "NOOB":
        return True
    else:
        return False

def istroof(val):
    s = str(val)
    # print ("s: " + s)
    # print ("val: " + val)
    
    if val is True or val is False or s == "WIN" or s == "FAIL":
        return True
    else:
        return False

def isnumbar(val):

    digits = ["0","1","2","3","4","5","6","7","8","9"]

    s = str(val)
    periodcount = 0
    valid = True

    # print ("s: " + s)
    # print ("val: " + val)

    for i in range(len(s)):
        character = s[i]

        if character == ".":
            periodcount += 1
            if periodcount > 1:
                valid = False
                break

        elif character == "-":
            if i != 0: # dapat sa unang index lang ung negative always kahit may negative 
                valid = False
                break
        elif character not in digits:
            valid = False
            break

    if periodcount == 0: # kung numbar (float) dapat merong isang period
        valid = False 

    if valid:
        return True
    else:
        return False

def isnumbr(val):


    digits = ["0","1","2","3","4","5","6","7","8","9"]
    s = str(val)
    valid = True

    # print ("s: " + s)
    # print ("val: " + val)


    for i in range(len(s)):
        character = s[i]

        if character == "-":
            if i != 0: # dapat sa unang index lang ung negative always kahit may negative 
                valid = False
                break
        elif character not in digits:
            valid = False
            break

    if valid:
        return True
    else:
        return False

def isyarn(val):


    s = str (val)
    
    if isnoob(val) == True or istroof(val) == True or isnumbar(val) or isnumbr(val):
        # kapag atleast one ay true ibig sabihin hindi na siya yarn atuoamtic
        return False

    hastext = False
    # convertible = False

    digits = ["0","1","2","3","4","5","6","7","8","9", ".", "-"]
    
    
    for i in range (len (s)):

        character = s[i]

        if character not in digits:
            hastext = True
            break

    if hastext:
        return True
    

    return False

def typecast(value, target = None, explicit = False):
    

    if isnoob(value):
        current = "NOOB"
    elif istroof(value):
        current = "TROOF"
    elif isnumbar(value):
        current = "NUMBAR"
    elif isnumbr(value):
        current = "NUMBR"
    elif isyarn(value):
        current = "YARN"
        
    else: 
        raise Exception("Cannot detect type")


    if not explicit and target is None:

        if current == "NUMBR":
            value = int (str(value))
            return value
        if current == "NUMBAR":
            value = float (str(value))
            return value

        
        if current == "TROOF":
            s = str(value)
            if s == "WIN" or value is True:
                return 1
            else:
                return 0

        digits = ["0","1","2","3","4","5","6","7","8","9"]

        if current == "YARN":
            s = str(value).strip()

            if s == "":
                return s  

            accepted = True
            periodcount = 0
            for i in range(len(s)):
                character = s[i]
                if character == ".":
                    periodcount += 1
                    if periodcount > 1:
                        accepted = False
                        break
                elif character == "-":
                    if i != 0:
                        accepted = False
                        break
                elif character not in digits:
                    accepted = False
                    break

            if not accepted:
                return s  

            if "." in s:
                value = float(s)
                return value
            else:
                value = int(s)
                return value


        
        if current == "NOOB":
            raise Exception("No implicit cast for NOOB.")




    if explicit and target is not None:
        
        

        s = str(value).upper()


        
        if target == "TROOF":

            if current == "NOOB":
                # NOOBs can be implicitly typecast into TROOF. Implicit typecasting to any other type except TROOF will result in an error.
                # Explicit typecasting of NOOBs is allowed and results to empty/zero values depending on the type.
                return "FAIL"
            if current == "YARN":
                if s != "": # if hindi empty
                    return "WIN"
                else: # if emoty
                    return "FAIL"
                
            if current == "NUMBR" or current == "NUMBAR":
                return "WIN" if float(s) != 0 else "FAIL"
                
            if current == "TROOF":
                return "WIN" if str(value) == "WIN" or value is True else "FAIL"

        
        
        if target == "NUMBR":
            if current == "NUMBAR":
                value = float(s)
                return int(value)
            if current == "NUMBR":
                point = float(s)
                return int(point)
            if current == "TROOF":
                if s == "WIN" or value is True:
                    return 1
                else:
                    return 0
                
    
            if current == "YARN":
                digits = ["0","1","2","3","4","5","6","7","8","9"]
                periodcount = 0

                for i in range(len(s)):
                    ch = s[i]
                    if ch == "-":
                        if i != 0:
                            return s  # fallback to string
                    elif ch == ".":
                        periodcount += 1
                    elif ch not in digits:
                        return s  # fallback to string

                try:
                    point = float(s)
                    return int(point)
                except:
                    return s  # fallback to string


            if current == "NOOB":
                return 0

        
        if target == "NUMBAR":
            if current == "NUMBAR":
                return float(s)
            if current == "NUMBR":
                return float(s)
            if current == "TROOF":
                if s == "WIN" or value is True:
                    return 1.0
                else:
                    return 0.0
                
    
            
            if current == "YARN":
                digits = ["0","1","2","3","4","5","6","7","8","9"]
                periodcount = 0

                for i in range(len(s)):
                    ch = s[i]
                    if ch == "-":
                        if i != 0:
                            return s
                    elif ch == ".":
                        periodcount += 1
                    elif ch not in digits:
                        return s

                try:
                    return float(s)
                except:
                    return s


            if current == "NOOB":
                return 0



        if target == "YARN":
            return s



        if target == "NOOB":
            return None

        raise Exception(f"Invalid explicit cast target '{target}'")



    raise Exception("Invalid typecast use")




def comparelogic(op, a, b):
   
    a = typecast(a)
    b = typecast(b)

    
    if op == "BOTH SAEM":
        return a == b

    
    if op == "DIFFRINT":
        return a != b

    raise Exception(f"Unknown comparison operator: {op}")





# O RLY and NO WAI (no MEBBE) ( partially working)
def conditional(tokens, i, symboltable, errors, output_callback, input_callback):

    def oic_index_helper(start_index): # helper for finding oic position
        for k in range(start_index, len(tokens)):
            if tokens[k]["value"] == "OIC":
                return k
        return None
    # error handling for unexpected oic
    if tokens[i]["value"] == "OIC":
        errors.append(f"Syntax Error: 'OIC' without matching 'O RLY?' at line {tokens[i]['line']}")
        output_callback(f"Syntax Error: 'OIC' without matching 'O RLY?'")
        return i + 1  
    
    # error handling for unexpected ya rly, no wai
    if tokens[i]["value"] in ["YA RLY", "NO WAI"]:
        errors.append(f"Syntax Error: '{tokens[i]['value']}' without matching 'O RLY?' at line {tokens[i]['line']}")
        output_callback(f"Syntax Error: '{tokens[i]['value']}' without matching 'O RLY?'")
        
        oic_index = oic_index_helper(i + 1)
        if oic_index is not None:
            return oic_index + 1
        else:
            errors.append("Syntax Error: Missing 'OIC'")
            output_callback("Syntax Error: Missing 'OIC'")
            return -1
    # checks if current token is O RLY
    if i >= len(tokens) or tokens[i]["value"] != "O RLY?":
        errors.append(f"Syntax Error: Expected 'O RLY?' at line {tokens[i]['line'] if i < len(tokens) else 'EOF'}.")
        output_callback(f"Syntax Error: Expected 'O RLY?' at line {tokens[i]['line'] if i < len(tokens) else 'EOF'}.")
        # jump to oic immediately if an error occured, find its position
        oic_index = oic_index_helper(i + 1)
        # 
        if oic_index is not None: 
            return oic_index + 1
        else:
            return -1
        

    # determines the expression before O RLY to be evaluated
    expr_end = i - 1
    stmt_boundaries = {"VISIBLE", "I HAS A", "GIMMEH", "IM IN YR", "O RLY?", 
                       "WTF?", "KTHXBYE", "WAZZUP", "HAI", "BUHBYE", "YA RLY", "NO WAI", "OIC"} # delimiters

    # scan backward to find the beginning of the expression before
    j = expr_end
    while j >= 0 and tokens[j]["value"] not in stmt_boundaries:
        j -= 1
    expr_start = j + 1 # beginning of expression

   # evaluates condition before O RLY?. if failed, jump to oic
    try:
        cond_val, _ = expression(tokens, expr_start, symboltable, output_callback)


    except Exception as e:
        errors.append(f"Error evaluating condition before O RLY?: {e}")
        output_callback(f"Error evaluating condition before O RLY?: {e}")

        # jump to oic immediately if an error occured, find its position
        oic_index = oic_index_helper(i + 1)
        # 
        if oic_index is not None: # stops
            return oic_index + 1 # if oic is found
        else:
            errors.append("Syntax Error: Missing OIC at end of conditional")
            output_callback("Syntax Error: Missing OIC at end of conditional")
            return -1

    # normalize expression result to troof
    try:
        troof = typecast(cond_val, target="TROOF", explicit=True)
    except Exception:
        if cond_val is True or str(cond_val) == "WIN":
            troof = "WIN"
        else:
            troof = "FAIL"

    # checks if next token is YA RLY, fails if not
    i += 1
    if i >= len(tokens) or tokens[i]["value"] != "YA RLY":
        errors.append(f"Syntax Error: Expected 'YA RLY' after O RLY? at line {tokens[i-1]['line'] if i-1 < len(tokens) else 'EOF'}.")
        output_callback(f"Syntax Error: Expected 'YA RLY' after O RLY? at line {tokens[i-1]['line'] if i-1 < len(tokens) else 'EOF'}.")
        # jump to oic immediately if an error occured, find its position
        oic_index = oic_index_helper(i + 1)
        # 
        if oic_index is not None: 
            return oic_index + 1
        else:
            return i + 1 
       
    i += 1
    yarly_start = i


    mebbe_positions = []
    k = yarly_start
    
    
    k = yarly_start
    skip_mode = False

    while k < len(tokens) and tokens[k]["value"] != "OIC":
        
        if tokens[k]["value"] == "OBTW":
            skip_mode = True

        elif tokens[k]["value"] == "TLDR":
            skip_mode = False

        elif not skip_mode and tokens[k]["value"] == "MEBBE":
            mebbe_positions.append(k)

        k += 1


    # scans starting from yarly_start to find no wai and oic
    nowai_pos = None
    nowai_block_start = None
    oic_index = None
    for k in range(yarly_start, len(tokens)): 
        v = tokens[k]["value"]
        if v == "NO WAI":
            nowai_pos = k
            nowai_block_start = k + 1 # no wai block itslef
        elif v == "OIC":
            oic_index = k
            break

    if oic_index is None:
        errors.append("Syntax Error: Missing 'OIC' at end of conditional.")
        output_callback("Syntax Error: Missing 'OIC' at end of conditional.")
        return -1

    # determines which block to execute
    is_true = (troof == "WIN" or troof is True or str(troof) == "WIN")
    if is_true: # ya rly block executes
        chosen_start = yarly_start
        chosen_end = nowai_pos if nowai_pos is not None else oic_index # ya rly block ends at no wai; oic if no wai does not exists


    # try MEBBE blocks
    executed_mebbe = False
    for mpos in mebbe_positions:
        # next token after mebbe should be xpr
        expr_start = mpos + 1
        mval, _ = expression(tokens, expr_start, symboltable, output_callback)
        if normalizetroof(mval) == "WIN":
            # execution mebbe block
            chosen_start = expr_start
            # find end
            endpos = mpos + 1
            while endpos < len(tokens) and tokens[endpos]["value"] not in ["MEBBE", "NO WAI", "OIC"]:
                endpos += 1
            chosen_end = endpos
            executed_mebbe = True
            break

    if executed_mebbe:
        pass


    else: # no wai executes if exists
        if nowai_block_start is not None: # choose no wai block if there is
            chosen_start = nowai_block_start
            chosen_end = oic_index
        else: # nothing to execute if there is no NO WAI block and condition is false
            chosen_start = None
            chosen_end = None

    # executes the chosen block
    if chosen_start is not None:
        index = chosen_start
        while index < chosen_end: # loops over chosen block until finished
            value = tokens[index]["value"]
            desc = tokens[index]["type"]

            # calls necessary functions depending on what token is found
            if value == "VISIBLE":
                index = visible(tokens, index, symboltable, output_callback)
                if index == -1 : return -1
                continue

            if value == "I HAS A":
                index = variabledeclaration(tokens, index, symboltable, errors)
                if index == -1 : return -1
                continue

            if desc == "Variable Identifier" and index + 1 < len(tokens) and tokens[index + 1]["value"] == "R":
                index = assignment(tokens, index, symboltable, errors,output_callback)
                if index == -1 : return -1
                continue

            if value == "GIMMEH":
                ret = gimmeh_input(tokens, index, symboltable, output_callback, input_callback)
                if ret == -1: # abort block if error occured
                    return oic_index + 1
                index = ret + 1 # advance the pointer to the token after the variable returned by gimmeh
                continue

            if value == "IM IN YR":
                index = loop(tokens, index, symboltable, errors, output_callback, input_callback)
                if index == -1 : return -1
                continue

            # advance if no handler matched
            index += 1

    # return index after oic
    return oic_index + 1

def switch_case(tokens, i, symboltable, errors, output_callback, input_callback):

    def oic_index_helper(start_index): # helper for finding oic position
        for k in range(start_index, len(tokens)):
            if tokens[k]["value"] == "OIC":
                return k
        return None
    
    if tokens[i]["value"] in ["OMG", "OMGWTF", "OIC"]:
        errors.append(f"Syntax Error: '{tokens[i]['value']}' without matching 'WTF?' at line {tokens[i]['line']}.")
        output_callback(f"Syntax Error: '{tokens[i]['value']}' without matching 'WTF?' at line {tokens[i]['line']}.")
        oic_index = oic_index_helper(i + 1)
        if oic_index is not None: 
            return oic_index + 1
        else:
            return -1
        

    # expect WTF?
    if i >= len(tokens) or tokens[i]["value"] != "WTF?":
        errors.append(f"Syntax Error: Expected 'WTF?' at line {tokens[i]['line'] if i < len(tokens) else 'EOF'}.")
        output_callback(f"Syntax Error: Expected 'WTF?' at line {tokens[i]['line'] if i < len(tokens) else 'EOF'}.")
        oic_index = oic_index_helper(i + 1)
        if oic_index is not None: 
            return oic_index + 1
        else:
            return -1

    # find selector expression start 
    expr_end = i - 1
    stmt_boundaries = {"VISIBLE","I HAS A","GIMMEH","IM IN YR","O RLY?","WTF?","KTHXBYE","HAI","BUHBYE"}
    j = expr_end
    while j >= 0 and tokens[j]["value"] not in stmt_boundaries:
        j -= 1
    selector_start = j + 1

    # evaluate selector once
    try:
        selector_val, _ = expression(tokens, selector_start, symboltable, output_callback)
    except Exception as e:
        errors.append(f"Error evaluating selector before WTF?: {e}")
        output_callback(f"Error evaluating selector before WTF?: {e}")
        oic_index = oic_index_helper(i + 1)
        if oic_index is not None: 
            return oic_index + 1
        else:
            return -1

    
    cases = []            
    default_block = None  
    depth = 0
    k = i + 1
    current_case_exprs = None
    current_block_start = None

    while k < len(tokens):
        v = tokens[k]["value"]

        if v == "WTF?":
            depth += 1
            k += 1
            continue

        if depth == 0 and v == "OMG":
            # close previous case if any
            if current_case_exprs is not None:
                cases.append((current_case_exprs, current_block_start, k))
            # parse one or more case expressions after OMG 
            expr_starts = []
            k += 1
            while k < len(tokens):
                # record start of this case expression
                expr_starts.append(k)
                try:
                    _, next_i = expression(tokens, k, symboltable, output_callback)
                except Exception:
                    # skip to next token and continue scanning when error
                    next_i = k + 1
                k = next_i
                # if next token is AN, continue to next case value
                if k < len(tokens) and tokens[k]["value"] == "AN":
                    k += 1
                    continue
                break
            # block starts at current k
            current_case_exprs = expr_starts
            current_block_start = k
            continue

        if depth == 0 and v == "OMGWTF":
            # close previous case if any
            if current_case_exprs is not None:
                cases.append((current_case_exprs, current_block_start, k))
                current_case_exprs = None
                current_block_start = None
            # default block starts after OMGWTF
            default_block = (k + 1, None)
            k += 1
            continue

        if v == "OIC":
            if depth == 0:
                oic_index = k
                # close any open case or default
                if current_case_exprs is not None:
                    cases.append((current_case_exprs, current_block_start, oic_index))
                if default_block is not None:
                    default_block = (default_block[0], oic_index)
                break
            else:
                depth -= 1
                k += 1
                continue

        k += 1

    oic_index = oic_index_helper(i + 1)
    if oic_index is None:
            errors.append("Syntax Error: Missing OIC at end of switch.")
            output_callback("Syntax Error: Missing OIC at end of switch.")
            return -1

    # evaluate cases in order
    matched = False
    chosen_start = None
    chosen_end = None

    for expr_starts, block_start, block_end in cases:
        for expr_i in expr_starts:
            try:
                case_val, _ = expression(tokens, expr_i, symboltable, output_callback)
            except Exception:
                case_val = None
            try:
                if comparelogic("BOTH SAEM", selector_val, case_val):
                    matched = True
                    chosen_start = block_start
                    chosen_end = block_end if block_end is not None else oic_index
                    break
            except Exception:
                # fallback to string compare
                if str(selector_val).strip() == str(case_val).strip():
                    matched = True
                    chosen_start = block_start
                    chosen_end = block_end if block_end is not None else oic_index
                    break
        if matched:
            break

    # if no match, use default if present
    if not matched and default_block is not None:
        chosen_start = default_block[0]
        chosen_end = default_block[1] if default_block[1] is not None else oic_index

      # executes the chosen block
    if chosen_start is not None:
        index = chosen_start
        while index < chosen_end: # loops over chosen block until finished
            value = tokens[index]["value"]
            desc = tokens[index]["type"]

            # calls necessary functions depending on what token is found
            if value == "VISIBLE":
                index = visible(tokens, index, symboltable, errors, output_callback)
                if index == -1 : return -1
                continue

            if value == "I HAS A":
                index = variabledeclaration(tokens, index, symboltable, errors)
                if index == -1 : return -1
                continue

            if desc == "Variable Identifier" and index + 1 < len(tokens) and tokens[index + 1]["value"] == "R":
                index = assignment(tokens, index, symboltable, errors,output_callback)
                if index == -1 : return -1
                continue

            if value == "GIMMEH":
                ret = gimmeh_input(tokens, index, symboltable, output_callback, input_callback)
                if ret == -1: # abort block if error occured
                    return oic_index + 1
                index = ret + 1 # advance the pointer to the token after the variable returned by gimmeh
                continue

            if value == "IM IN YR":
                index = loop(tokens, index, symboltable, errors, output_callback, input_callback)
                if index == -1 : return -1
                continue

            if value == "O RLY?":
                index = conditional(tokens, index, symboltable, errors, output_callback, input_callback)
                if index == -1 : return -1
                continue
            
            index += 1

    return oic_index + 1


def analyze(tokens, input_callback, output_callback):
    symboltable = {}
    errors = []
    outputs = []

    # First, Check if HAI and KTHXBAI is there 
    if startend(tokens, output_callback) == -1:
        return 

    i = 0
    # Start of Interpreter: Loop through the tokens
    while i < len(tokens):
        
        currenttoken = tokens[i]
        desc = currenttoken["type"]
        value = currenttoken["value"]

        # Features Implemented according to scoring table:

        # USER INPUT: GIMMEH
        if value == "GIMMEH":
            # GIMMEH var
            i = gimmeh_input(tokens, i, symboltable, output_callback, input_callback)
            
            if (i < 0):
                break
            continue

        if value == "OBTW":
            # skip until  makaencounter TLDR
            i += 1
            while i < len(tokens) and tokens[i]["value"] != "TLDR":
                i += 1
            i += 1  # skip TLDR
            continue


        # if value == "WTF?":
        #     i = switchcase(tokens, i, symboltable, errors, output_callback)
        #     continue

            
        # VARIABLES: I HAS A / ITZ literal / ITZ expression
        if value == "I HAS A":  # Variable Declaration
            # # I HAS A c ITZ SUM OF a AN b
            i = variabledeclaration(tokens, i, symboltable, output_callback)
            
            if(i < 0):
                break
            continue



        if desc == "Variable Identifier":
            if i + 2 < len(tokens) and tokens[i+1]["value"] == "IS NOW A":
                varname = tokens[i]["value"]
                vartype = tokens[i+2]["value"]  # NUMBR / NUMBAR / TROOF / YARN / NOOB

                oldvalue = getsymboltable(symboltable, varname)
                newvalue = typecast(oldvalue, target=vartype, explicit=True)
                updatesymboltable(symboltable, varname, newvalue)

                i = i + 3   # skip VAR | IS NOW A | TYPE
                continue



        if desc == "Variable Identifier" and i + 1 < len(tokens) and tokens[i + 1]["value"] == "R":
            # age R 21
            # kapag variable identifier current index description, and kasunod is R 
            # pass mo ung current index whicharacter contains variable identifier then sa assignment process value

            i = assignment(tokens, i, symboltable, errors, output_callback)
            continue
        
        # USER OUTPUT: VISIBLE 
        if value == "VISIBLE":
            i = visible(tokens, i, symboltable, output_callback)

            if (i < 0):
                break
            continue

        if value == "IM IN YR":
            i = loop(tokens, i, symboltable, errors, output_callback)
            continue

        if value in ["O RLY?", "YA RLY", "NO WAI", "OIC"]:
            i = conditional(tokens, i, symboltable, errors, output_callback, input_callback)
            if i < 0:
                break
            continue
        if value == "WTF?":
            i = switch_case(tokens, i, symboltable, errors, output_callback, input_callback)
            if i < 0:
                break
            continue
        i += 1 
    
    return symboltable





def functiondefinition(tokens, i, symboltable, output_callback):
    
    # HOW IZ I <function name> [YR <parameter1> [AN YR <parameter2> [AN YR <parameter3> ...]]]
    #     BTW function body
    # IF U SAY SO    

    startindex = i

    if tokens[i]["value"] != "HOW IZ I":
        output_callback(f"Syntax Error (line {tokens[i]['line']}): Expected HOW IZ I at function definition.")
        return i + 1

    i = i + 1

    # <function name> -> variable identifier
    if tokens[i]["type"] != "Variable Identifier":
        output_callback(f"Syntax Error (line {tokens[i]['line']}): Invalid function name - Not a Variable Identifier.")
        return None, -1
    
    functionname = tokens[i]["value"]

    i = i + 1

    parameters = []

    while i < len(tokens) and tokens[i]["value"] == "YR":
        i = i + 1
        
        if tokens[i]["type"] != "Variable Identifier":
            output_callback(f"Syntax Error (line {tokens[i]['line']}): Invalid parameter name - Not a Variable Identifier.")
            return None, -1
        
        parameters.append(tokens[i]["value"])
        i = i + 1

        if tokens[i]["value"] == "AN":
            i = i + 1

    bodystart = i
    bodyend = None

    for j in range(i, len(tokens)):
        if tokens[j]["value"] == "IF U SAY SO":
            bodyend = j
            break

    if bodyend == None:
        output_callback(f"Syntax Error (line {tokens[bodystart]['line']}): Missing IF U SAY SO at end of function '{functionname}'.")
        return i

    bodytokens = []
    j = bodystart
    while j < bodyend:
        bodytokens.append(tokens[j])
        j = j + 1

    functiondata = {}
    functiondata["parameters"] = parameters
    functiondata["body"] = bodytokens
    functiondata["isfunction"] = True

    added = addsymboltable(symboltable, functionname, functiondata)

    if not added:
        output_callback(f"Semantic Error (line {tokens[i-1]['line']}): Function '{functionname}' already exists.")

    return bodyend + 1



def functionreturn(tokens, i, symboltable, output_callback):

    i = i + 1
    
    value, i = expression(tokens, i, symboltable, output_callback)

    return value, i



def functioncall(tokens, i, symboltable, output_callback):

    # I IZ <function name> [YR <expression1> [AN YR <expression2> AN YR <expression2>]] MKAY

    if tokens[i]["value"] != "I IZ":
        output_callback(f"Syntax Error (line {tokens[i]['line']}): Expected I IZ.")
        return None, i + 1
    
    i = i + 1

    if i >= len(tokens) or tokens[i]["type"] != "Variable Identifier":
        output_callback(f"Syntax Error (line {tokens[i]['line']}): Missing function name.")
        return None, i

    functionname = tokens[i]["value"]

    i = i + 1

    function = getsymboltable(symboltable, functionname)

    if function is None:
        output_callback("Semantic Error (line " + str(tokens[i-1]["line"]) + "): Function '" + functionname + "' not defined.")
        return None, i

    arguments = []

    while i < len(tokens) and tokens[i]["value"] == "YR":
        i = i + 1

        value, i = expression(tokens, i, symboltable, output_callback)
        arguments.append(value)

        if i < len(tokens) and tokens[i]["value"] == "AN":
            i = i + 1

    if i >= len(tokens) or tokens[i]["value"] != "MKAY":
        output_callback(f"Syntax Error (line {tokens[i]['line']}): Missing MKAY at function call.")
        return None, i

    i = i + 1

    parameters = function["parameters"]
    body = function["body"]

    if len(arguments) != len(parameters):
        output_callback(f"Semantic Error: Function '{functionname}' in functioncall should be {len(parameters)} in arguments.")
        return None, i


    # local is ung container for the local function assignemnts, esp kapag meron kang mga global variable
    # ibig sabihin within the function mo lang maaccess ung mga ssignmentsn a yun (un ung susundin mo)

    # found yr -> balik na
    # pag found YR ->ibabalik yung value at ilalagay sa global IT
    local = {}
    index = 0

    for p in parameters:
        local[p] = arguments[index]
        index = index + 1

    local["IT"] = "NOOB"

    j = 0
    returned = False
    returnvalue = "NOOB"

    while j < len(body):

        token = body[j]["value"]

        if token == "FOUND YR":
            ret, nextpos = functionreturn(body, j, local, output_callback)
            returnvalue = ret
            returned = True
            break




        if token == "GTFO":
            returnvalue = "NOOB"
            returned = True
            break


        if token == "VISIBLE":
            j = visible(body, j, local, output_callback)

            if "IT" in local:
                local["IT"] = local["IT"]
            else:
                local["IT"] = "NOOB"

            continue

        if token == "I HAS A":
            j = variabledeclaration(body, j, local, output_callback)
            continue

        if body[j]["type"] == "Variable Identifier":
            if j + 1 < len(body) and body[j+1]["value"] == "R":

                # capture var name BEFORE calling assignment
                assignedvar = body[j]["value"]

                j = assignment(body, j, local, [], output_callback)

                # update IT manually
                local["IT"] = local[assignedvar]

                continue

        j = j + 1

    symboltable["IT"] = returnvalue
    return returnvalue, i
