import unittest
import alu

class ALU_tests(unittest.TestCase):

    '''make sure values in -32768 to 32767 return the exact same number
       after executing the 16_bit function in the ALU'''

    def test_to_16bit_in_range_values(self) :

        self.assertEqual(alu.to_16bit(78),78)
        self.assertEqual(alu.to_16bit(0),0)
        self.assertEqual(alu.to_16bit(32767),32767)
        self.assertEqual(alu.to_16bit(-12767),-12767)
        self.assertEqual(alu.to_16bit(-32768), -32768)

    '''make sure overflow values 32768 to 65535 wrap to negative values
       after executing the 16_bit function in the ALU'''
    
    def test_to_16bit_overflow_values(self) :

        self.assertEqual(alu.to_16bit(32768),-32768)
        self.assertEqual(alu.to_16bit(45034),-20502)
        self.assertEqual(alu.to_16bit(32800),-32736)

    '''make sure underflow values -32769 to -65535 wrap to positive values
        after executing the 16_bit function in the ALU'''
        
    def test_to_16bit_underflow_values(self) :

        self.assertEqual(alu.to_16bit(-32769),32767)
        self.assertEqual(alu.to_16bit(-61536),4000)
        self.assertEqual(alu.to_16bit(-47372),18164)

    '''make sure values beyond 16 bits >=65536 or <= -65536 gets cut to 16bits
            after executing the 16_bit function in the ALU'''

    def test_to_16bit_wrap_around(self) :

        self.assertEqual(alu.to_16bit(70000),4464)
        self.assertEqual(alu.to_16bit(-100879),30193)
        self.assertEqual(alu.to_16bit(100000),-31072)
        self.assertEqual(alu.to_16bit(65536),0)
        self.assertEqual(alu.to_16bit(-65536),0)

    '''testing 16-bit signed addition for 
       normal in-range values, overflow, and underflow'''
    
    def test_Add(self) :

        self.assertEqual(alu.Add(-10,7),-3)
        self.assertEqual(alu.Add(-32766,434),-32332)
        self.assertEqual(alu.Add(32767,3),-32766)
        self.assertEqual(alu.Add(23456,34875),-7205)
        self.assertEqual(alu.Add(-32768,-1),32767)

    '''testing 16-bit signed subtraction for
       normal values, zero, overflow and underflow'''
    
    def test_Subt(self) :

        self.assertEqual(alu.Subt(15,10),5)
        self.assertEqual(alu.Subt(5,12),-7)
        self.assertEqual(alu.Subt(10,-5),15)
        self.assertEqual(alu.Subt(42,0),42)
        self.assertEqual(alu.Subt(32767,-1),-32768)
        self.assertEqual(alu.Subt(-32768,1), 32767)

    '''testing 16-bit signed multiplication for
       normal values, signs, zero, overflow, underflow, and wrap-around '''

    def test_Mult(self) :

        self.assertEqual(alu.Mult(6,7),42)
        self.assertEqual(alu.Mult(5,-12),-60)
        self.assertEqual(alu.Mult(-90,-5),450)
        self.assertEqual(alu.Mult(42,0),0)
        self.assertEqual(alu.Mult(32767,1),32767)
        self.assertEqual(alu.Mult(200,200),-25536)
        self.assertEqual(alu.Mult(-200,200),25536)
        self.assertEqual(alu.Mult(1000,100),-31072)

    '''testing 16-bit signed division for
       normal values, zero, overflow, and truncation'''
    
    def test_Div(self) :

        self.assertEqual(alu.Div(25,5),5)
        self.assertEqual(alu.Div(36,-9),-4)
        self.assertEqual(alu.Div(-18,2),-9)
        self.assertEqual(alu.Div(-9,-9),1)
        self.assertEqual(alu.Div(0,32767),0)
        self.assertEqual(alu.Div(7,2),3)
        self.assertEqual(alu.Div(-7,2),-3)
        self.assertEqual(alu.Div(-32768,-1),-32768)
        self.assertEqual(alu.Div(1000,1),1000)

    ''' testing the error message when divided by zero'''

    def test_Div_by_zero(self) :

        with self.assertRaises(ZeroDivisionError):
            alu.Div(10,0)

    ''' test 16-bit bitwise AND for 
    normal values, zero mask, all-ones mask, and negatives'''

    def test_And(self) :
        self.assertEqual(alu.And(12,10),8)
        self.assertEqual(alu.And(1234,0),0)
        self.assertEqual(alu.And(1234,-1),1234)
        self.assertEqual(alu.And(-1,-1),-1)
        self.assertEqual(alu.And(-32768,32767),0)

    ''' test OR for normal values, zero identity, all-ones, and negatives'''

    def test_Or(self):
        self.assertEqual(alu.Or(12,10),14)
        self.assertEqual(alu.Or(1234,0),1234)
        self.assertEqual(alu.Or(1234,-1),-1)
        self.assertEqual(alu.Or(-32768,32767),-1)

    ''' test NOT for zero, positive, negative, and boundary values'''
    def test_Not(self):
        self.assertEqual(alu.Not(0),-1)
        self.assertEqual(alu.Not(-1),0)
        self.assertEqual(alu.Not(7),-8)
        self.assertEqual(alu.Not(32767),-32768)
        self.assertEqual(alu.Not(-32768),32767)

    '''test if the Accumulator register is cleaned '''

    def test_Clear(self) :
        self.assertEqual(alu.Clear(),0)
    

