#!/usr/bin/env python3
def find_the_redheads( value : dict) -> list[str]: 
    list1 =[f"{k}" for k,v in value.items() if v =="red" ]
    return list1

dupont_family = {
"florian": "red",
"marie": "blond",
"virginie": "brunette",
"david": "red",
"franck": "red"
}
print(find_the_redheads(dupont_family))