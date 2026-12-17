#!/usr/bin/env python3
import sys 

if (len(sys.argv)-1)<=1:
    print("none")
else:     
    for param in reversed(sys.argv):
        if(param != sys.argv[0]):
            print(param)