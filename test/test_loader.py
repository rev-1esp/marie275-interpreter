import unittest
import loader

class Loader_tests(unittest.TestCase):

    """ TESTING THE clean_lines FUNCTON"""

    def test_clean_lines(self) :

        #testing normal lines no comments no extra spaces
        text="Load X\nAdd Y"
        expected=[(1,"Load X"),(2,"Add Y")]
        self.assertEqual(loader.clean_lines(text),expected)

        #testing lines with white spaces
        text="   Load X     \n\t  Halt\t"
        expected=[(1,"Load X"),(2,"Halt")]
        self.assertEqual(loader.clean_lines(text),expected)

        #testing inline 1 comment
        text="   Load X / load variable X"
        expected=[(1,"Load X")]
        self.assertEqual(loader.clean_lines(text),expected)

        #testing inline multipule comments
        text="   Load X / load variable X /another comment /more comments"
        expected=[(1,"Load X")]
        self.assertEqual(loader.clean_lines(text),expected)

        #testing comment only lines
        text="   / load variable X /another comment /more comments"
        expected=[]
        self.assertEqual(loader.clean_lines(text),expected)

        #testing empty lines
        text=""
        expected=[]
        self.assertEqual(loader.clean_lines(text),expected)

        #testing empty lines with white space
        text=" \t\n                       "
        expected=[]
        self.assertEqual(loader.clean_lines(text),expected)

        #testing Window (\r\n) line endings
        text="   Load X     \r\n\t  Halt\t"
        expected=[(1,"Load X"),(2,"Halt")]
        self.assertEqual(loader.clean_lines(text),expected)

    """ TESTING THE parse_line FUNCTION"""

    def test_parse_line(self) :

        """ VALID CASES"""

        #testing the No label with operand
        text="Load X"
        expected=(None,"Load","X")
        self.assertEqual(loader.parse_line(1,text),expected)

        #testing the No label No operand
        text="Halt"
        expected=(None,"Halt",None)
        self.assertEqual(loader.parse_line(1,text),expected)

        #testing the label with operand
        text="Loop, Add X"
        expected=("Loop","Add","X")
        self.assertEqual(loader.parse_line(8,text),expected)

        #testing the label no operand
        text="END, Halt"
        expected=("END","Halt",None)
        self.assertEqual(loader.parse_line(1,text),expected)

        #testing the label with numbers, underscores, and white spaces
        text="Loop_1 , Add    X"
        expected=("Loop_1","Add","X")
        self.assertEqual(loader.parse_line(2,text),expected)

        """ ERROR CASES"""

        #Invalid label case 1: starts with a digit
        text="1Loop , Add    X"
        with self.assertRaises(loader.LoadError):
            loader.parse_line(8,text)

        #Invalid label case 2: contains a special charecter
        text="Loo-p , Add    X"
        with self.assertRaises(loader.LoadError):
            loader.parse_line(1,text)
        
        #Invalid label case 3: Empty label
        text=" , Add    X"
        with self.assertRaises(loader.LoadError):
            loader.parse_line(1,text)

        #too many operands
        text=" Add X Y"
        with self.assertRaises(loader.LoadError):
            loader.parse_line(1,text)

        #No-operand function with an operand
        text="Clear X"
        with self.assertRaises(loader.LoadError):
            loader.parse_line(1,text)

        #Instruction requires an operand but its not given
        text="Jump"
        with self.assertRaises(loader.LoadError):
            loader.parse_line(1,text)

        #a label with no instruction after
        text="Loop,   "
        with self.assertRaises(loader.LoadError):
            loader.parse_line(1,text)

    """ TESTING THE parse_number FUNCTION """

    def test_parse_number(self) :


        """Decimal Valid cases"""

        #case 1: Zero
        self.assertEqual(loader.parse_number(1,"DEC", "0"),0)

        #case 2: Positive number
        self.assertEqual(loader.parse_number(1,"DEC", "42"),42)

        #case 3: Negative number
        self.assertEqual(loader.parse_number(1,"DEC", "-15"),-15)

        # 16-bit boundaries (upper / lower)
        self.assertEqual(loader.parse_number(1,"DEC", "-32768"),-32768)
        self.assertEqual(loader.parse_number(1,"DEC", "32767"),32767)

        #lowercase/mixed-case directive:
        self.assertEqual(loader.parse_number(1,"dec", "10"),10)
        self.assertEqual(loader.parse_number(1,"DeC", "15"),15)

        """Decimal Error cases"""

        #a non numerical text sent instead of numbers
        with self.assertRaises(loader.LoadError):
            loader.parse_number(1,"DEC","abc")

        #float numbers sent instead of integer numbers
        with self.assertRaises(loader.LoadError):
            loader.parse_number(1,"DEC","2.71")

        #past the upper/lower limits
        with self.assertRaises(loader.LoadError):
            loader.parse_number(1,"DEC","32768")

        with self.assertRaises(loader.LoadError):
            loader.parse_number(1,"DEC","-32769")

        """Hexadecimal Valid cases"""

        #case 1: Zero
        self.assertEqual(loader.parse_number(1,"HEX", "0"),0)
        
        #case 2: Positive number
        self.assertEqual(loader.parse_number(1,"HEX", "000A"),10)
        
        #case 3: Negative number
        self.assertEqual(loader.parse_number(1,"HEX", "FFFF"),-1)
        
        # 16-bit boundaries (upper / lower)
        self.assertEqual(loader.parse_number(1,"HEX", "7FFF"),32767)
        self.assertEqual(loader.parse_number(1,"HEX", "8000"),-32768)
        
        #lowercase/mixed-case directive:
        self.assertEqual(loader.parse_number(1,"hex", "00ff"),255)
        self.assertEqual(loader.parse_number(1,"HeX", "00ff"),255)

        """Hexadecimal Error cases"""
        
        #Invalid Hex character
        with self.assertRaises(loader.LoadError):
            loader.parse_number(1,"HEX","GGGG")
        
        #more than 16-bits (just past the upper limit 0xFFFF)
        with self.assertRaises(loader.LoadError):
            loader.parse_number(1,"HEX","10000")
        
        #Negative hex value (just below lower limit 0x0)
        with self.assertRaises(loader.LoadError):
            loader.parse_number(1,"HEX","-1")
 
    """ TESTING  build_symbol_table FUNCTION"""

    def test_build_symbol_table(self) :

        """Valid cases"""

        #testing the symbol table should map each label to its 0 based memory address
        #testing parsed_lines has all lines in order
        cleaned=[
            (1,"Load X"),
            (3,"Loop, Add Y"),
            (5,"X, DEC 5")
        ]
        symbol_table,parsed_lines=loader.build_symbol_table(cleaned)
        expected_symbols={"Loop": 1,"X":2}
        expected_parsed=[
            (1,0,None,"Load","X"),
            (3,1,"Loop","Add","Y"),
            (5,2,"X","DEC","5"),
        ]
        self.assertEqual(symbol_table,expected_symbols)
        self.assertEqual(parsed_lines,expected_parsed)

        #testing Empty input returns empty 
        self.assertEqual(loader.build_symbol_table([]),({},[]))

        """Error cases"""

        #program exceeds 4096 words
        cleaned=[(i+1,"Halt")for i in range (4097)]
        with self.assertRaises(loader.LoadError):
            loader.build_symbol_table(cleaned)

        #Label is a reserved instruction
        cleaned=[
            (1,"Add, Add X")
        ]
        with self.assertRaises(loader.LoadError):
            loader.build_symbol_table(cleaned)

        #Label is a reserved directive (case insensitive)
        cleaned=[
            (1,"DEC, HEX 1") #could be dec Hex HEX it is not case sensitive
        ]
        with self.assertRaises(loader.LoadError):
            loader.build_symbol_table(cleaned)

        #Duplicate label
        cleaned=[
            (1,"Loop, Add X"),
            (2,"Loop, Subt Y")
        ]
        with self.assertRaises(loader.LoadError):
            loader.build_symbol_table(cleaned)

    """TESTING load_program FUNCTION"""

    def test_load_program(self):

        """Valid cases"""

        source="""
        Load X
        Skipcond 400
        Jump 00A
        Halt
        X, DEC 5
        Y, HEX 000F
        """
        memory,symbol_table,cleaned=loader.load_program(source)

        #Memory size is 4096
        self.assertEqual(len(memory),4096)

        #label storing
        self.assertEqual(symbol_table,{"X":4,"Y": 5})

        #make sure all adresses pass
        self.assertEqual(memory[0],("Load",4))

        #the condition code as a string
        self.assertEqual(memory[1],("Skipcond","400"))

        #direct Hex address
        self.assertEqual(memory[2],("Jump",10))

        #no operand instruction
        self.assertEqual(memory[3],("Halt",None))

        #label values
        self.assertEqual(memory[4], 5)
        self.assertEqual(memory[5], 15)

        #unused slotes after the program ends
        self.assertEqual(memory[6],0)

        """ Error cases"""

        #empty source text after cleaning
        source=""
        with self.assertRaises(loader.LoadError):
            loader.load_program(source)

        #Invalid Skipcond value
        source="""
        Skipcond 999
        """
        with self.assertRaises(loader.LoadError):
            loader.load_program(source)

        #invalid hex address
        source="""
        Load MissingLabel!
        """
        with self.assertRaises(loader.LoadError):
             loader.load_program(source)

        """hex address out of range >4095 and <0"""

        #hex address >4095
        source="""
        Load 1000
        """
        with self.assertRaises(loader.LoadError):
             loader.load_program(source)

        #hex address <0
        source="""
        Load -1
        """
        with self.assertRaises(loader.LoadError):
            loader.load_program(source)

        #unknown instruction of directive
        source="""
        Foo X
        """
        with self.assertRaises(loader.LoadError):
            loader.load_program(source)
        





