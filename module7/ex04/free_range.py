#!/usr/bin/env python3
import sys 

if (len(sys.argv) !=3) or (int(sys.argv[1])> int(sys.argv[2])):
    print("none")
else: 
    value1 = int(sys.argv[1])
    value2 = int(sys.argv[2])
    list1 = list(range(value1,value2+1))
    print(list1)