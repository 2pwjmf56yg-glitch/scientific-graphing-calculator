My attempt at a calculator with Python, was inspired after taking Calculus. 

EARLY VERSION RIEMANN SUM

byArrowkeys.py was my first try, which calculates the area under a line(drawn using arrow keys after selecting a starting point with curser) using a rectangular Riemann sum.

GRAPHING CALCULATOR -- early version

byInput.py was then my first attempt at making a graphing calculator & parser using inputted equations.
byinputgraph.py is used to take in your equation and make the graph. Can handle polynomials and rational roots, do not use '=' or parenthesis unless on an exponent. can also calculate the area under the curve made using a left Riemann sum.

GRAPHING & SCIENTIFIC CALCULATOR

parser.py is my best attempt at making a parser, can easily add more functions and is very flexible.
graph.py uses parser.py to generate points for different x_values, making a 700x700 px graph.
In Calculator.py, you can choose between making a graph or evaluating a 0 variable expression. can use any trigonometric function, as well as hyperbolic trig functions, as well as logarithmic functions and many others. Still cannot use '=', however can use parenthesis anywhere. Using the scientific mode will show in the terminal the steps the parser takes to evaluate the expression
