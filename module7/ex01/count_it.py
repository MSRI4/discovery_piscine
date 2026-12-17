#!/usr/bin/env python3
import sys

if len(sys.argv) == 1:
    print("none")
    sys.exit()
else: 
    print(f"parameters: {len(sys.argv)-1}")
    for item in sys.argv[1:] :
        print(f"{item} : {len(item)}" )
