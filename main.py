import my_module
print('factorial is',my_module.fact(6))
my_module.even_odd(8)
'''
from my_module import fact,even_odd
fact(5)
even_odd(8)

from my_module import *
even_odd(6)
'''
from ex_primenumber import isprime
isprime(5)