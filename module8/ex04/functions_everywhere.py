#!/usr/bin/env python3
import sys
def shrink(value : str):
    print( value[:8])

def enlarge(value:str) :
    if len(value)<8:
        while len(value) < 8:
            value+="z"
    print(value)      

if len(sys.argv) >1:
    for item in sys.argv[1:]:
        if len(item)>8:
            shrink(item)
        elif len(item)<8:
            enlarge(item)
        else:
            print(item)
else:
    print("none")