import re
import math
from fractions import Fraction

pi = math.pi
e = math.e


def is_number(token):
    try:
        float(token)
        return True
    except ValueError:
        return False

def tokenize(equation):
    pattern = r"\s*(pi|e|sin|cos|tan|asin|acos|atan|csc|sec|cot|sinh|cosh|tanh|asinh|acosh|atanh|csch|sech|coth|ln|log|sqrt|abs|\d+(?:\.\d+)?|[+\-*^/()|]|[x])"
    tokens = re.findall(pattern, equation)
    tokens = [float(token) if is_number(token) else token for token in tokens]
    
    for i in range(len(tokens)-1):
        if isinstance(tokens[i], float) and i+1 < len(tokens) and tokens[i+1] == 'x':
            tokens.insert(i+1, '*')
        elif isinstance(tokens[i], float) and i+1 < len(tokens) and tokens[i+1] == '(':
            tokens.insert(i+1, '*')
        elif isinstance(tokens[i], float) and i+1 < len(tokens) and tokens[i+1] in functions:
            tokens.insert(i+1, '*')
        
        if tokens[i] == 'pi':
            tokens[i] = pi
        elif tokens[i] == 'e':
            tokens[i] = e

        elif tokens[i] == '|':
            j = i +1
            while j < len(tokens):
                if tokens[j] == '|':
                    tokens[j] = ')' 
                    j = len(tokens)
                else:
                    j+= 1
            tokens[i] = '('
            tokens.insert(i,'abs')


    tokens.insert(0, '(')
    tokens.append(')')

    return tokens

class parse:
    global functions,operators
    operators = ['+','-','*','/','^']
    functions = ['sin', 'cos','tan','asin','acos','atan','csc','sec','cot','sinh', 'cosh','tanh','asinh','acosh','atanh','csch','sech','coth','ln','log','sqrt', 'abs']
    plus,min,mul,div,exp,par = [],[],[],[],[],[]
    operator = None
    part = []

    def __init__(self, equation):
        self.equation = equation

    def count_operators(self):
        for token in self.equation:
            if token in operators:
                if token == '+':
                    self.plus.append(1)
                elif token == '-':
                    self.min.append(1)
                elif token == '*':
                    self.mul.append(1)
                elif token == '/':
                    self.div.append(1)
                elif token == '^':
                    self.exp.append(1)
                elif token == ')':
                    self.par.append(1)
                


    def calculate_expression(self, a, b, operator):
        if a == None or b == None:
            return None
        else:
            if operator == '^':
                if a == 0:
                    return 0
                else:
                    b = Fraction(b).limit_denominator(100)
                    
                    if b.denominator != 1:
                        if a < 0 and b.denominator % 2 != 0:
                            a = a*-1
                            cmplx = float(round(a**b, 4))
                            cmplx *= -1
                            return cmplx
                        elif a < 0 and b.denominator % 2 == 0:
                            return None          
                        else:
                            return round(a ** b, 4)
                    else:
                        return round(a**b,4)
            
            elif operator == '*':
                return round(a * b, 4)
            elif operator == '/':
                if b == 0:
                    return None
                else:
                    return round(a / b, 4)
            elif operator == '+':
                return a + b    
            elif operator == '-':
                return a - b  

    def calculate_function(self, a, b):
        if b == None:
            return None
        else:
            if a == 'sin':
                return round(math.sin(b),4)
            elif a == 'cos':
                return round(math.cos(b),4)
            elif a == 'tan':
                if b != pi/2:
                    return round(math.tan(b),4)
                else: return None
            elif a == 'asin':
                return round(math.asin(b),4)
            elif a == 'acos':
                return round(math.acos(b),4)
            elif a == 'atan':
                return round(math.atan(b),4)
            elif a == 'csc':
                if b <= -1 or b >= 1:
                    return round(1 / math.sin(b),4)
                else: return None
            elif a == 'sec':
                if b <= -1 or b >= 1:
                    return round(1 / math.cos(b),4)
                else: return None
            elif a == 'cot':
                return round(1 / math.tan(b),4)
            
            elif a == 'sinh':
                return round(math.sinh(b),4)
            elif a == 'cosh':
                return round(math.cosh(b),4)
            elif a == 'tanh':
                return round(math.tanh(b),4)
            elif a == 'asinh':
                return round(math.asinh(b),4)
            elif a == 'acosh':
                return round(math.acosh(b),4)
            elif a == 'atanh':
                return round(math.atanh(b),4)
            elif a == 'csch':
                if b != 0:
                    return round(1 / math.sinh(b),4)
                else: return None
            elif a == 'sech':
                if 0 < b <= 1:
                    return round(1 / math.cosh(b),4)
                else: return None
            elif a == 'coth':
                if b < -1 or b > 1:
                    return round(1 / math.tanh(b),4)
                else: return None         
        
        if a == 'ln':
            if b <= 0:
                return None
            else:
                return round(math.log(b),4)
        elif a == 'log':
            if b <= 0:
                return None
            else:
                return round(math.log10(b),4)
        elif a == 'sqrt':
            if b < 0:
                return None
            else:
                return round(math.sqrt(b),4)
        elif a == 'abs':
            return round(abs(b),4)
        

    def marissa(self):
        j = 0
        pc = 0
        while ')' in self.equation:
            while j < len(self.equation):
                if self.equation[j] == ')':
                    pc = int(j-1)
                    break
                else:
                    j+= 1
            while pc >= 0:
                if self.equation[pc] == '(':                       
                    self.part = self.equation[pc+1:j]
                    break
                else: pc -= 1

            self.equation[pc:j+1]= self.evaluate_expression(self.part)
            print(f'eq {self.equation}')    
            pc,j = 0,0   

        return self.equation[0]             


    def evaluate_operators(self, operator, part):
        self.count_operators()
        j = len(part) - 1
        while '^' in part:
            while j > 0:
                if part[j] == '^':
                    a = part[j-1]
                    b = part[j+1]
                    self.operator = '^'
                    tot = self.calculate_expression(a,b,self.operator)
                    part[j-1:j+2] = [tot]

                    j = len(part) - 1
                else: 
                    j-= 1

            print(f'part: {part}')

        j = 0
        
        while operator in part:
            while j < len(part):
                if part[j] == operator:
                    a = part[j-1]
                    b = part[j+1]
                    self.operator = operator
                    tot = self.calculate_expression(a,b, self.operator)
                    part[j-1:j+2] = [tot]

                    j = 0
                else:
                    j+= 1

            print(f'part: {part}')
    
    def evaluate_functions(self, function, part):
        j = 0
        while function in part:
            while j < len(part) - 1:
                if part[j] == function:
                    a = part[j]
                    b = part[j+1]
                    tot = self.calculate_function(a,b)
                    part[j:j+2] = [tot]

                    j = 0
                else:
                    j += 1
            
    
    
    def evaluate_expression(self,part):
        #trig functions
        self.evaluate_functions('sin', part)
        self.evaluate_functions('cos', part)
        self.evaluate_functions('tan', part)
        self.evaluate_functions('asin', part)
        self.evaluate_functions('acos', part)
        self.evaluate_functions('atan', part)
        self.evaluate_functions('csc', part)
        self.evaluate_functions('sec', part)
        self.evaluate_functions('cot', part)
        #hyperbolic trig functions
        self.evaluate_functions('sinh', part)
        self.evaluate_functions('cosh', part)
        self.evaluate_functions('tanh', part)
        self.evaluate_functions('asinh', part)
        self.evaluate_functions('acosh', part)
        self.evaluate_functions('atanh', part)
        self.evaluate_functions('csch', part)
        self.evaluate_functions('sech', part)
        self.evaluate_functions('coth', part)
        #other functions
        self.evaluate_functions('ln', part)
        self.evaluate_functions('log', part)
        self.evaluate_functions('sqrt', part)
        self.evaluate_functions('abs', part)
        #normal operations
        self.evaluate_operators('*',part)
        self.evaluate_operators('/',part)
        self.evaluate_operators('+',part)
        self.evaluate_operators('-',part)

        return part

        

def main():
    equation = input("Your equation: ")
    print(f"inputted equation: {equation}")
    equation = tokenize(equation)
    print(equation)
    parse(equation).marissa()


