#!/usr/bin/env python3 

def famous_births(value :dict):
    for item in sorted(value.values(), key=lambda x:x["date_of_birth"]):
        print(f"{item['name']} was born in {item['date_of_birth']}")

women_scientists = {
"ada": { "name": "Ada Lovelace", "date_of_birth": "1815" },
"cecilia": { "name": "Cecila Payne", "date_of_birth": "1900" },
"lise": { "name": "Lise Meitner", "date_of_birth": "1878" },
"grace": { "name": "Grace Hopper", "date_of_birth": "1906" }
}    

famous_births(women_scientists)