#!/usr/bin/env python3
def array_of_names(value: dict)-> list[str]:
    list1= [f"{k.capitalize()} {v.capitalize()}" for k,v in value.items()]
    return list1

persons = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}
print(array_of_names(persons))    