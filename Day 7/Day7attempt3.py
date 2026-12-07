import re
from decimal import Decimal

from z3 import *
from enum import Enum

import numpy as np

# instructions = open("Input.txt").readlines()
instructions = open("Test2.txt").readlines()

# Enum for constraint types
class ConstraintType(Enum):
    LOCATION = 0
    RELATIVE = 1
    MIDPOINT = 2

# Array to store all parsed constraints
constraints = []
# Array to store all labels and the constraints they are mentioned in
labels = {}

# Parse all constraints
location_re = re.compile(r"([A-Z]+) is at ([0-9]+),([0-9]+)")
relative_re = re.compile(r"([A-Z]+) is ([+-][0-9]+),([+-][0-9]+) from ([A-Z]+)")
midpoint_re = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")

index = 0

for instruction in instructions:
    #Specified location
    location_match = location_re.match(instruction)
    if location_match:
        if location_match.group(1) not in labels.keys():
            labels[location_match.group(1)] = []
        labels[location_match.group(1)].append(index)
        constraints.append((ConstraintType.LOCATION, location_match.group(1), float(location_match.group(2)), float(location_match.group(3))))

    #Relative location
    relative_match = relative_re.match(instruction)
    if relative_match:
        if relative_match.group(1) not in labels.keys():
            labels[relative_match.group(1)] = []
        labels[relative_match.group(1)].append(index)
        if relative_match.group(4) not in labels.keys():
            labels[relative_match.group(4)] = []
        labels[relative_match.group(4)].append(index)

        constraints.append((ConstraintType.RELATIVE, relative_match.group(1), float(relative_match.group(2)), float(relative_match.group(3)), relative_match.group(4)))

    #Midpoints
    midpoint_match = midpoint_re.match(instruction)
    if midpoint_match:
        if midpoint_match.group(1) not in labels.keys():
            labels[midpoint_match.group(1)] = []
        labels[midpoint_match.group(1)].append(index)
        if midpoint_match.group(2) not in labels.keys():
            labels[midpoint_match.group(2)] = []
        labels[midpoint_match.group(2)].append(index)
        if midpoint_match.group(3) not in labels.keys():
            labels[midpoint_match.group(3)] = []
        labels[midpoint_match.group(3)].append(index)

        constraints.append((ConstraintType.MIDPOINT, midpoint_match.group(1), midpoint_match.group(2), midpoint_match.group(3)))

    index += 1

print("Parsed all given instructions")
print(constraints)
print(labels)

def solve_for(target_label, constraints):
    # Find all relevant constraints
    relevant_constraints = set()
    relevant_labels = {target_label}
    to_visit = labels[target_label]
    while len(to_visit) > 0:
        index = to_visit.pop()
        if index in relevant_constraints:
            continue
        relevant_constraints.add(index)

        current = constraints[index]

        labels_to_investigate = []
        match current[0]:
            case ConstraintType.LOCATION:
                pass
            case ConstraintType.RELATIVE:
                labels_to_investigate += [current[1], current[4]]
            case ConstraintType.MIDPOINT:
                labels_to_investigate += [current[1], current[2], current[3]]

        for label in labels_to_investigate:
            if label in relevant_labels:
                continue
            relevant_labels.add(label)
            to_visit += labels[label]



    print(relevant_labels)
    print(relevant_constraints)

    label_variables = {}
    for label in relevant_labels:
        label_variables[label] = (Real(f"X_{label}"), Real(f"Y_{label}"))

    s = Solver()

    for index in relevant_constraints:
        constraint = constraints[index]
        match constraint[0]:
            case ConstraintType.LOCATION:
                s.add(label_variables[constraint[1]][0] == constraint[2])
                s.add(label_variables[constraint[1]][1] == constraint[3])
            case ConstraintType.RELATIVE:
                s.add(label_variables[constraint[1]][0] == label_variables[constraint[4]][0] + constraint[2])
                s.add(label_variables[constraint[1]][1] == label_variables[constraint[4]][1] + constraint[3])
            case ConstraintType.MIDPOINT:
                s.add(label_variables[constraint[1]][0] == (label_variables[constraint[2]][0] + label_variables[constraint[3]][0]) / 2)
                s.add(label_variables[constraint[1]][1] == (label_variables[constraint[2]][1] + label_variables[constraint[3]][1]) / 2)

    print(s.check())
    m = s.model()
    print(m)
    return m[label_variables[target_label][0]], m[label_variables[target_label][1]]


print(f"SHOVEL at {solve_for("SHOVEL", constraints)}")
print(f"X at {solve_for("X", constraints)}")