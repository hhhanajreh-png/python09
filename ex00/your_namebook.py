#!/usr/bin/env python3

def array_of_names(persons):
    namse =[]
    for first, last in persons.items():
        full_name = first.capitalize() + " " +last.capitalize()
        namse.append(full_name)

    return namse

persone = {    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"}    

print(array_of_names(persone))