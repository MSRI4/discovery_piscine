#!/usr/bin/env python3
import sys
import re 

if (len(sys.argv)-1 !=2):
    print("none")
    sys.exit()
    
value1 = sys.argv[1]
value2 =sys.argv[2]

if (len(re.findall(value1,value2)) ==0 ) :
    print("none")
else:  
    print(len(re.findall(value1,value2)))