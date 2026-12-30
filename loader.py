import re 
"""
This set down is for checking valid instructions
beacuse the user might mess up the instructions and 
we need to check if they are valid or not
"""

the_correct_instructions = {
    "load":"Load","store":"Store","add":"Add","subt":"Subt","clear":"Clear","mult":"Mult","div":"Div","and":"And","or":"Or"
    ,"input":"Input","output":"Output","jump":"Jump","skipcond":"Skipcond","halt":"Halt","not":"Not"
}

"""
This set down is used to just clearfy the instructions 
that don't have operands
"""
without_operands = {
    "clear","halt","input","output","not"
}

""" 
This set down is used to specify the way values should be stored 
and there're alot more but the program only supports these two for now
"""
the_way_to_store = { 
    "HEX","DEC"
}
valid_skipcond = {"000","400","800"}

"""just a custom error class to handle errors in the loader"""
class LoadError(Exception):
    pass


#just a function to clean the lines and remove comments and empty lines
def clean_lines(text):
    cleaned = []
    for num , raw in enumerate(text.splitlines(), start=1):
       code_part=raw.split("/",1)[0].strip()
       if not code_part:
           continue
       cleaned.append((num, code_part))
    return cleaned 

"""
 this function down splits the cleaned line  and checks if label is valid and 
consider some of loading errors and also checks if the instruction is valid or not and if it has the right number of operands
"""

def parse_line(num,code_part):
    if "," in code_part:
        left, right = code_part.split(",",1)
        label=left.strip()
        rest= right.strip()

        if not re.match(r"^[A-Za-z][A-Za-z0-9_]*$", label):
            raise LoadError(f"Line {num}: Invalid label '{label}'")

        if not rest:
            raise LoadError(f"Line {num}: Label '{label}' has no instruction")
    else:
        label = None
        rest= code_part

    parts = rest.split()
    operation = parts[0]    
    op_lower = operation.lower()
    if len(parts)== 1:
        operand = None
    elif len(parts) == 2:
        operand = parts[1]
    else:
        raise LoadError(f"Line {num}: Too many operands in '{code_part}'") 

    if op_lower in without_operands and operand is not None:
        raise LoadError(f"Line {num}: '{operation}' does not take an operand")

    if op_lower not in without_operands and operand is None:
        raise LoadError(f"Line {num}: '{operation}' requires an operand")

    return label, operation, operand

              
"""
this function down checks if the value is valid and also checks if the value is in the right range and 
also checks if the value is in the right format
"""

def parse_number(num , directive , value_str):
    mode = directive.upper()
    if mode == "DEC":
        try:
            number= int(value_str,10)
        except ValueError:
            raise LoadError(f"Line {num}: Invalid decimal value '{value_str}'")

        if not (-32768<= number <= 32767):
            raise LoadError(f"Line {num}: Decimal value '{value_str}' out of 16-bit range")
        
        return number
    
    elif mode == "HEX":
        try:
            number = int(value_str,16)
        except ValueError:
            raise LoadError(f"Line {num}: Invalid hexadecimal value '{value_str}'")

        if not (0 <= number <= 0xFFFF):
            raise LoadError(f"Line {num} : hexadecimal value '{value_str}' out of 16-bit range")

        if number >= 0x8000:
            number-= 0x10000

        return number  

"""this function down builds the symbol table and checks for duplicate labels and also checks if the label is a reserved instruction or directive"""

def build_symbol_table(cleaned_lines):
    if(len(cleaned_lines) > 4096):
        raise LoadError(f"Program exceeds MARIE's 4096-word memory limit ({len(cleaned_lines)} words)")

    symbol_table={}
    parsed_lines=[]

    for address, (num, code_part) in enumerate(cleaned_lines):
        label ,operation, operand = parse_line(num, code_part)     

        if label is not None:
            if label.lower() in the_correct_instructions or label.upper() in the_way_to_store:
                raise LoadError(f"Line {num}: Label '{label}' cannot be a reserved instruction or directive")

            if label in symbol_table:
                raise LoadError(f"Line {num}: Duplicate label '{label}' ")

            symbol_table[label] = address
        parsed_lines.append((num, address , label, operation ,operand))

    return symbol_table, parsed_lines        


""" this function down is the main function that loads the program and checks for errors and returns the memory and symbol table"""

def load_program(souce_text):
    cleaned=clean_lines(souce_text)
    if not cleaned:
        raise LoadError("Program is empty (no instructions or data found)")

    symbol_table, parsed_lines = build_symbol_table(cleaned)
    memory: list = [0] * 4096

    for num, address, label, operation, operand in parsed_lines:
        op_lower = operation.lower()
        if operation.upper() in the_way_to_store:
            memory[address] = parse_number(num, operation, operand)

        elif op_lower in the_correct_instructions:
            canonical_op = the_correct_instructions[op_lower]
            
            if op_lower in without_operands:
                memory[address] = (canonical_op, None)

            elif canonical_op == "Skipcond":
                if operand not in valid_skipcond:
                    raise LoadError(f"Line {num}: Invalid Skipcond condition '{operand}'")
                memory[address] = (canonical_op, operand)   

            else:
                if operand in symbol_table:
                    target=symbol_table[operand] 
                else:
                    try:
                        target=int(operand,16)
                    except ValueError:
                        raise LoadError(f"Line {num}: Undefined label or invalid address '{operand}'")

                    if not (0 <= target <= 4095):
                        raise LoadError(f"Line {num}: Address '{operand}' out of memory range (0-4095)")

                memory[address] = (canonical_op, target)

        else:
            raise LoadError(f"Line {num}: Invalid instruction or directive '{operation}'")      

    return memory, symbol_table , cleaned            

