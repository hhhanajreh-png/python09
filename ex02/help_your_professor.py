#!/usr/bin/env python3

def avarage(studaents):
    return sum(studaents.values())/ len(studaents)

class_3B = {
    "marine": 18,
    "jean": 15,
    "coline": 8,
    "luc": 9
}

class_3C = {
    "quentin": 17,
    "julie": 15,
    "marc": 8,
    "stephanie": 13
}

print(f"avarage foe class 3B: {avarage(class_3B)}.")
print(f"avarage foe class 3C: {avarage(class_3C)}.")
