import graph
import parser as par



choice = input('graphing calculator or scientific calculator? (g/s): ')

if choice == 'g':
    graph.main()
elif choice == 's':
    par.main()
else:
    print('invalid input')

