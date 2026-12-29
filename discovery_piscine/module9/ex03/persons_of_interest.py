#!/usr/bin/env python3

def famous_births(persons):
    for person in sorted(persons.values(), key=lambda person: person["date_of_birth"]):
        print(person["name"], "is a great scientist born in", str(person["date_of_birth"]) + ".")


persons = {
    "ada": {
        "name": "Ada Lovelace",
        "date_of_birth": 1815
    },
    "lise": {
        "name": "Lise Meitner",
        "date_of_birth": 1878
    },
    "cecilia": {
        "name": "Cecilia Payne",
        "date_of_birth": 1900
    },
    "grace": {
        "name": "Grace Hopper",
        "date_of_birth": 1906
    }
}

famous_births(persons)
