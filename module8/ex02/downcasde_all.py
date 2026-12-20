#!/usr/bin/env python3
import sys

def downcase_it(value:str) :
    print( value.lower())

if len(sys.argv) < 2 :
    print("none")
else: 
    for item in sys.argv[1:]:
        downcase_it(item)