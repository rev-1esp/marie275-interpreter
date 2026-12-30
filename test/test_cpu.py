import unittest
import cpu

class Cpu_tests(unittest.TestCase):

    def test_read_data(self) :

        """Valid case"""

        #reading an integer
        memory=[5]
        self.assertEqual(cpu.read_data(memory,0,1),5)

        """Error case"""

        #reading an instruction as data
        memory=[("Load",0)]
        with self.assertRaises(RuntimeError):
            cpu.read_data(memory,0,1)

    def test_run_cpu(self):

        """Valid cases"""

        """load store and halt"""

        memory: list=[0]*4096
        memory[0]=("Load",3)
        memory[1]=("Store",4)
        memory[2]=("Jump",10)
        memory[3]=99
        memory[10]=("Halt",None)

        cleaned=[(1,"Load 4"),(2,"Store 5"),(3,"Jump 10"),(4,"Halt")]
        trace=cpu.run_cpu(memory,[],cleaned,trace=True)

        #did Store work?
        self.assertEqual(memory[4],99)

        #checks the 4th slot in the first tuple did AC become 99?
        self.assertEqual(trace[0][3],99)

        #making sure halt stopped the program
        self.assertEqual(len(trace),4)

        #PC>=len(cleaned) doesn't crash with IndexError
        self.assertEqual(trace[-1][1],10)

        """Arithmetic operations work"""

        memory :list=[0]*4096
        memory[0]=("Load",6)
        memory[1]=("Add",7)
        memory[2]=("Subt",7)
        memory[3]=("Mult",7)
        memory[4]=("Div",7)
        memory[5]=("Halt",None)
        memory[6]=10
        memory[7]=2

        cleaned=[(1,"Load 6"),(2,"Add 7"),(3,"Subt 7"),(4,"Mult 7"),(5,"Div 7"),(6,"Halt")]
        trace=cpu.run_cpu(memory,[],cleaned,trace=True)

        #make sure of AC value
        self.assertEqual(trace[0][3],10)

        #Add works
        self.assertEqual(trace[1][3],12)

        #Subt works
        self.assertEqual(trace[2][3],10)

        #Mult works
        self.assertEqual(trace[3][3],20)

        #Div works
        self.assertEqual(trace[4][3],10)

        """Logic operations"""

        memory :list=[0]*4096
        memory[0]=("Load",6)
        memory[1]=("And",7)
        memory[2]=("Or",7)
        memory[3]=("Not",None)
        memory[4]=("Clear",None)
        memory[5]=("Halt",None)
        memory[6]=10
        memory[7]=2

        cleaned=[(1,"Load 6"),(2,"And 7"),(3,"Or 7"),(4,"Not"),(5,"Clear"),(6,"Halt")]
        trace=cpu.run_cpu(memory,[],cleaned,trace=True)
        
        #And works
        self.assertEqual(trace[1][3], 2)
        
        #Or works
        self.assertEqual(trace[2][3], 2)
        
        #Not works
        self.assertEqual(trace[3][3],-3)
        
        #clear works
        self.assertEqual(trace[4][3], 0)

        """Skipcond"""

        cleaned=[(1,"Load"),(2,"Skipcond"),(3,"Clear"),(4,"Halt")]

        def run_skip_cond(val,cond):
            memory :list=[0]*4096
            memory[0]=("Load",4)
            memory[1]=("Skipcond",cond)
            memory[2]=("Clear",None)
            memory[3]=("Halt",None)
            memory[4]=val
            return cpu.run_cpu(memory,[],cleaned,trace=True)

        """trace length 3= skipped Clear Load->Skip->Halt
           trace length 4= did not skip Clear Load->Skip->Clear->Halt"""

        # cond="000" skip if AC<0
        self.assertEqual(len(run_skip_cond(0,"000")),4)
        self.assertEqual(len(run_skip_cond(10,"000")),4)
        self.assertEqual(len(run_skip_cond(-10,"000")),3)
            
        # cond="400" skip if AC==0
        self.assertEqual(len(run_skip_cond(0,"400")),3)
        self.assertEqual(len(run_skip_cond(10,"400")),4)
        self.assertEqual(len(run_skip_cond(-10,"400")),4)

        # cond="800" skip if AC>0
        self.assertEqual(len(run_skip_cond(0,"800")),4)
        self.assertEqual(len(run_skip_cond(10,"800")),3)
        self.assertEqual(len(run_skip_cond(-10,"800")),4)


        """Erroe cases"""

        #landing on an int
        memory:list=[0]*4096
        memory[0]=5
        cleaned=[(1,"5")]
        with self.assertRaises(RuntimeError):
            cpu.run_cpu(memory,[],cleaned,trace=True)

        """out of range cases"""

        #PC out of range (jump to a negative value)
        memory:list=[0]*4096
        memory[0]=("Jump, -1")
        cleaned=[(1,"Jump -1")]
        with self.assertRaises(RuntimeError):
            cpu.run_cpu(memory,[],cleaned,trace=True) 

        #PC out of range >4096 **the length is 4096 but the last index is 4095
        memory:list=[0]*4096
        memory[0]=("Jump, 4096")
        cleaned=[(1,"Jump 4096")]
        with self.assertRaises(RuntimeError):
            cpu.run_cpu(memory,[],cleaned,trace=True)

        """Division by zero"""

        memory :list=[0]*4096
        memory[0]=("Load",4)
        memory[1]=("Div",3)
        memory[2]=("Halt",None)
        memory[3]=0
        memory[4]=10
        cleaned=[(1,"Load 4"),(2,"Div 3"),(3,"Halt")]
        with self.assertRaises(RuntimeError):
            cpu.run_cpu(memory,[],cleaned,trace=True)

        """No Input left"""
        memory :list=[0]*4096
        memory[0]=("Input",None)
        memory[1]=("Halt",None)          #doesn't make a difference
        cleaned=[(1,"Input"),(2,"Halt")]
        with self.assertRaises(RuntimeError):
            cpu.run_cpu(memory,[],cleaned,trace=True)

        """Infinite loop too many steps"""

        memory :list=[0]*4096
        memory[0]=("Jump",0)
        cleaned=[(1,"Jump 0")]
        with self.assertRaises(RuntimeError):
            cpu.run_cpu(memory,[],cleaned,trace=True)




