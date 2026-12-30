import alu 
def error(line_number,message):
    raise RuntimeError("Error (line "+str(line_number)+"): "+message)
    
def read_data(memory,operand,line_number):
    if operand < 0 or operand >= 4096:
        error(line_number,"Operand out of range")
        
    if type(memory[operand]) != int:
        error (line_number,"Reading an instruction as data")
        
    return memory[operand]

def run_cpu(memory,inputs,cleaned,trace=False):
    #the registers:
    AC=0
    PC=0
    ###########
    running = True
    steps=0
    line_number=1
    trace_list=[]
#fetch:
    while running: 
        steps+=1
        output_value=None
        
        if steps > 100000:
            error(line_number,"Too many steps")

        if PC < 0 or PC >= 4096:
           error(line_number,"PC out of range")

        if PC<len(cleaned):
            line_number = cleaned[PC][0]


        current = memory[PC]
        if type(current)== int:
            error(line_number,"Executing data")
            
        PC_before=PC
        PC+=1
        #Decode:
        instruction = current[0]
        operand = current[1]
##############################################################
    #store\load :
        if instruction=="Load":
            AC=read_data(memory,operand,line_number)
            
        elif instruction=="Store":
            memory[operand]=AC
#############################################################
    #arithmetic operations: (add\subt\mult\div)
        elif instruction=="Add":
            AC=alu.Add(AC,read_data(memory,operand,line_number))

        elif instruction=="Subt":
            AC=alu.Subt(AC,read_data(memory,operand,line_number))

        elif instruction=="Mult":
            AC=alu.Mult(AC,read_data(memory,operand,line_number))

        elif instruction=="Div":
            num=read_data(memory,operand,line_number)
            if num==0:
                error(line_number,"Division by zero")
                
            AC=alu.Div(AC,num)
#################################################################
    #logic operations: (not\ or \and)
        elif instruction=="And":
            AC=alu.And(AC,read_data(memory,operand,line_number))

        elif instruction=="Or":
            AC=alu.Or(AC,read_data(memory,operand,line_number))

        elif instruction=="Not":
            AC=alu.Not(AC)

################################################################

        elif instruction=="Clear":
            AC= alu.Clear()

        elif instruction=="Jump":
            PC=operand

        elif instruction=="Skipcond":
            if operand == "000" and AC < 0 :
                PC+=1
                
            elif operand == "400" and AC == 0 :
                PC+=1
                
            elif operand == "800" and AC > 0 :
                PC+=1

        elif instruction=="Input":
            if len(inputs)==0:
                error(line_number,"No input left")
                
            AC=inputs.pop(0)

        elif instruction=="Output":
            print(AC)
            output_value=AC

        elif instruction=="Halt":
            running = False
            
        if trace:
            trace_list.append((steps,PC_before,instruction,AC,PC,output_value))
            
    return trace_list





