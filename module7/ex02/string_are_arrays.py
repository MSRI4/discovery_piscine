#!/usr/bin/env python3 
import sys

if len(sys.argv) !=2 :
    print("none")
else:
    counter = sys.argv[1].count("z")
    if counter == 0:
        print("none")
    else:
        print("z"*counter)