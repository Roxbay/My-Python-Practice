import math
import os
import random
import re
import sys

# The main print section ( Input from user )
def main_input():
    x = int(input())
    result(x)

# The process to get the x result
def result(value):   

    # Not Weird Condition
    if (value % 2 == 0 and value >=2 and value <=5 or value % 2 == 0 and value > 20):
        print("Not Weird")

    # Weird Condition
    elif (value % 2 == 1 or value % 2 == 0 and value >=6 and value <=20):
        print ("Weird")

main_input()