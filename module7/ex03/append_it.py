#!/usr/bin/env python3
import sys

if len(sys.argv) < 2:
    print("none")
else :
    for item in sys.argv[1:] :
        if item.find("ism",len(item)-3)==-1:
            print(item+"ism")