


def evaluate_expression(equation_eval):
    global area
    area = float(0)
    running_total = []
    total = 0
    terms = 1
    fractional_complex = False
    divisors = []
    coefficients = []
    exponentials = []
    fractional_powers = []
    complex_eval = 1
    complex_reset = 1

    xdiv = []
    xmul =[]

    constant = 0

    for  j in range(len(equation_eval)):

        if equation_eval[j] in Digit:
            
            if j+1 < len(equation_eval) and equation_eval[j+1] in Operator:
                if j-1 >= 0 and equation_eval[j-1] != '**' and equation_eval[j-1] != '/':
                    if equation_eval[j+1] != '/':
                        constant += int(equation_eval[j])
                        coefficients.append(0)
                        exponentials.append(0)


            elif j+1 < len(equation_eval) and equation_eval[j+1] in x:
                coefficients.append(int(equation_eval[j]))
            
            elif j+1 == len(equation_eval) and equation_eval[j-1] != '**' and equation_eval[j-1] != '/':
                constant += int(equation_eval[j])
                coefficients.append(0)
                exponentials.append(0)
                fractional_powers.append(1)
            
            if j-1 >= 0 and equation_eval[j-1] == '/':               
                if j-2 >= 0 and equation_eval[j-2] in Digit:
                    if j+1 < len(equation_eval) and equation_eval[j+1] =='x':
                        coefficients.append(float(equation_eval[j]) / float(equation_eval[j+2]))
                        divisors.append(1)
                    else:
                        if equation_eval[j-3] != '**' and equation_eval[j-3] != 'x' and equation_eval[j-3] != '(':                            
                            constant += float(equation_eval[j-2]) / float(equation_eval[j])
                            divisors.append(1)
                        elif equation_eval[j-3] == '(':
                            exponentials.append(int(equation_eval[j-2]))
                            fractional_powers.append(int(equation_eval[j])) 
                            divisors.append(1)
                            if int(equation_eval[j]) % 2 != 0:
                                pass
                            elif int(equation_eval[j-2]) == 1:
                                fractional_complex = True
                            elif int(equation_eval[j]) % int(equation_eval[j-2]) == 0:
                                fractional_complex = True
                        elif equation_eval[j-3] == '**':
                            divisors.append(equation_eval[j])
                            exponentials.append(equation_eval[j-2])
                            fractional_powers.append(1)
                            

                else:
                    divisors.append(int(equation_eval[j]))
            
        if equation_eval[j] in Operator:
            if equation_eval[j] == '**':
                if j+1 < len(equation_eval) and equation_eval[j+1] in Digit:
                    if j+2 < len(equation_eval) and equation_eval[j+2] == '/':
                        pass
                    else:
                        exponential = int(equation_eval[j+1])
                        exponentials.append(exponential)
                        fractional_powers.append(1)

                
                        
            elif equation_eval[j] == '-':
                if j+1 < len(equation_eval):
                    if equation_eval[j+1] in Digit:
                        if j+2 < len(equation_eval) and equation_eval[j+2] in x :
                            coefficients.append(-int(equation_eval[j+1]))
                        elif j+2 < len(equation_eval) and equation_eval[j+2] == '/':
                            coefficients.append(-int(equation_eval[j+1]))
                        else:  
                            constant -= int(equation_eval[j+1])
                    
                terms += 1
            elif equation_eval[j] == '+':
                terms += 1

        if equation_eval[j] in x:
            if j-1 < 0:
                coefficients.append(1)
            if j-1 >=0 and equation_eval[j-1] in Operator and equation_eval[j-1] != '**' and equation_eval[j-1] != '/':
                if equation_eval[j-1] == '-':
                    coefficients.append(-1)
                else:
                    coefficients.append(1)

            if j+1 == len(equation_eval) and equation_eval[j-1] != '/':
                divisors.append(1)

            if j+1 < len(equation_eval) and equation_eval[j+1] != '**':
                exponentials.append(1)
                fractional_powers.append(1)
            if j+1 < len(equation_eval) and equation_eval[j+1] != '/' and equation_eval[j+1] != '**' and equation_eval[j+1] in Operator:
                if j-1 >= 0 and equation_eval[j-1] != '/' and equation_eval[j-1] != '**' and equation_eval[j-1]: 
                    divisors.append(1)

            elif j+1 < len(equation_eval) and equation_eval[j+1] == '**':
                if j+3 < len(equation_eval) and equation_eval[j+3] in Operator and equation_eval[j+3] != '/':
                    if j-1 >= 0 and equation_eval[j-1] != '/':
                        divisors.append(1)
                    elif j-1 < 0:
                        divisors.append(1)
                elif j+3 >= len(equation_eval):
                    divisors.append(1)

                elif j+3 >= len(equation_eval):
                    divisors.append(1)
                    


            elif j+1 == len(equation_eval):
                exponentials.append(1)
                fractional_powers.append(1)

            if j-1 >= 0 and equation_eval[j-1] == '/':
                xdiv.append(1)
                xmul.append(0)
                divisors.append(1)

                coefficients.append(int(equation_eval[j-2]))
            else:
                xdiv.append(0)
                xmul.append(1)
        if constant > 0:
            divisors.append(1)
            xdiv.append(0)

    total = float(constant)

    print(f'terms: {terms}')
    print(f'coefficients: {len(coefficients)}, {coefficients}')       
    print(f'exponentials: {len(exponentials)}, {exponentials}')
    print(f'divisors: {len(divisors)}, {divisors}')
    print(f'constant: {constant}')
    print(f'fractional powers: {len(fractional_powers)}, {fractional_powers}')

    #calculating graph
    
    for i in range(int(-15e5), int(35e5)):
        x_value = float(i/1e5)


        if x_value == float(0) and float(1) in xdiv:
            continue
        if x_value < float(0) and fractional_complex == True:
            continue

        for term in range(0,terms):
            if x_value < 0:
                complex_eval = -1
                if int(exponentials[term]) != 1:
                    complex_reset = 1
                else:
                    complex_reset = -1
            else:
                complex_eval = 1
                complex_reset = 1
            

            running_total.append(
            (float(coefficients[term]) / float(divisors[term]))
            * ((((float(x_value)* complex_eval) ** 
            ((float(exponentials[term])/float(fractional_powers[term])) * (1 - 2 * xdiv[term]))))* complex_reset)
)
        total += float(sum(running_total))
        points.append((i/1e5, round(total, 5)))

        running_total.clear()
        total = constant
        
        ##visual graph
    for i in range(int(-15e2), int(35e2)):
        x_value = float(i/1e2)
    
        if x_value == float(0) and float(1) in xdiv:
            continue
        if x_value < float(0) and fractional_complex == True:
            continue

        for term in range(0,terms):
            if x_value < 0:
                complex_eval = -1
                if int(exponentials[term]) != 1:
                    complex_reset = 1
                else:
                    complex_reset = -1
            else:
                complex_eval = 1
                complex_reset = 1
            

            running_total.append(
            (float(coefficients[term]) / float(divisors[term]))
            * ((((float(x_value)* complex_eval) ** 
            ((float(exponentials[term])/float(fractional_powers[term])) * (1 - 2 * xdiv[term]))))* complex_reset)
)
        total += float(sum(running_total))
        visual_points.append((((i/5e2)*70) + (700 / 10 * 3), ((total) * -70)/ 5 + ((700 / 10) * 7)))

        running_total.clear()
        total = constant

def riemann_sum(lowerbound,upperbound):
    area = 0
    for i in range(len(points)):
        if float(lowerbound) <= points[i][0] <= float(upperbound):
            area += points[i][1]*1/10**5
    return area

def main1():

    plus, minus, multiply, divide, exponent = '+', '-', '*', '/', '**'

    global Operator, Digit, x, equation_eval, running_total, points, visual_points

    points = []
    visual_points = []
    Operator = []
    Digit = []
    x = []
    equation_eval = []
    running_total = []
    parenthesis = []
    sines = []
    cosines = []
    
    lower_bound = float(0)
    upper_bound = float(0)
    
    equation = input("Enter your equation (in terms of x): ")
    original = list(equation)

    number = ""

    for item in original:
        if item.isdigit():
            number += item
        else:
            if number != "":
                equation_eval.append(number)
                number = ""
            equation_eval.append(item)

    if number != "":
        equation_eval.append(number)

    
    print(equation_eval)
    print(f"Equation eval: {equation_eval}")

    for i, character in enumerate(equation_eval):
        if character in(
            '+',
            '-',
            '*',
            '^',
            '/'
        ):
            if character=='^':
                Operator.append('**')
            else:
                Operator.append(character)
            equation_eval[i] = Operator[-1]

        elif character.isdigit():
            Digit.append(character)
            equation_eval[i] = Digit[-1]
        
        elif character in  ('x'):
            x.append(character)
            equation_eval[i] = x[-1]
        elif character in ('(', ')'):
            parenthesis.append(character)
            equation_eval[i] = parenthesis[-1]
        elif character == 's':
            sines.append(character)
            equation_eval[i] = sines[-1]
        else:
            equation_eval.remove(character)

    print(f"Equation eval: {equation_eval}")
    print(f"Operator: {Operator}")
    print(f"Digit: {Digit}")
    print(f"x: {x}")
    print(f'sines: {sines}')

    evaluate_expression(equation_eval)

    lower_bound = input('lower bound (-15:35):')
    upper_bound = input('upper bound (-15:35):')

    integral = riemann_sum(lower_bound, upper_bound)
    
    print(f'Area: {integral}')

    
    #for i in range(0, 11):
        #points.append((i, i * int(equation_eval[-1])))

    #for point in points:
        #print(point)
