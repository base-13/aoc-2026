from copy import deepcopy

relation_pairs = set()

with open("input.txt") as f:
    for connections in f.read().splitlines():
        n1 = connections.split("-")[0]

        for n2 in connections.split("-")[1].split(","):
            relation_pairs.add(tuple(sorted((int(n1), int(n2)))))

relationsd = {}
for relation in relation_pairs:
    if relation[0] not in relationsd:
        relationsd[relation[0]] = [relation[1]]
    else:
        relationsd[relation[0]].append(relation[1])
    if relation[1] not in relationsd:
        relationsd[relation[1]] = [relation[0]]
    else:
        relationsd[relation[1]].append(relation[0])


new_relationsd = deepcopy(relationsd)

# we keep removing edges till we only have 1 element with no relations
while len(relationsd) != 1:
    for element, relations in relationsd.items():
        # remove outermost edges, a corner have 2 relations, edge have 3, inner elements have 4
        if len(relations) in (3, 2):
            for related_element in new_relationsd.pop(element):
                new_relationsd[related_element].remove(element)

    relationsd = deepcopy(new_relationsd)

print(tuple(relationsd.keys())[0])
