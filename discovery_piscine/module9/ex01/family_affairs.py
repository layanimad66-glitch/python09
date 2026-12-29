#!/usr/bin/env python3

def find_the_redheads(family):
    redheads = filter(lambda name: family[name] == "red", family.keys())
    return list(redheads)


family = {
    "florian": "red",
    "david": "red",
    "lea": "blonde",
    "franck": "red"
}

print(find_the_redheads(family))
