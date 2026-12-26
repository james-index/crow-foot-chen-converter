
# Crow's Foot to Chen Converter

print("\nCROW'S FOOT TO CHEN CONVERTER")
print("-----------------------------")

# Get entity information

entities = []

for number in range(2):

    print(f"\nENTITY {number + 1}")

    entity_name = input("Enter entity name: ").upper()

    attributes_input = input(
        "Enter attributes, separated by commas: "
    )

    attributes = [
        attribute.strip()
        for attribute in attributes_input.split(",")
    ]

    entity = {
        "name": entity_name,
        "attributes": attributes
    }

    entities.append(entity)


# Get relationship information

print("\nRELATIONSHIP")
print("------------")

relationship_name = input(
    "Enter relationship description: "
).upper()

print("\nSelect cardinality:")
print("1. One-to-one (1:1)")
print("2. One-to-many (1:N)")
print("3. Many-to-one (N:1)")
print("4. Many-to-many (M:N)")

choice = input("\nEnter choice (1-4): ")

cardinalities = {
    "1": "1:1",
    "2": "1:N",
    "3": "N:1",
    "4": "M:N"
}

if choice not in cardinalities:
    print("Invalid choice.")
    exit()

relationship = {
    "name": relationship_name,
    "entity_one": entities[0]["name"],
    "entity_two": entities[1]["name"],
    "cardinality": cardinalities[choice]
}


# Build complete model

model = {
    "entities": entities,
    "relationships": [relationship]
}


# Display model summary

print("\nMODEL SUMMARY")
print("-------------")

for entity in model["entities"]:
    print(entity["name"])

for relationship in model["relationships"]:
    print(
        f"{relationship['entity_one']} "
        f"-- {relationship['name']} -- "
        f"{relationship['entity_two']}"
    )
    print(f"Cardinality: {relationship['cardinality']}")


# Display entities

print("\nENTITIES CREATED")
print("----------------")

for entity in entities:

    print(f"\nEntity: {entity['name']}")

    for attribute in entity["attributes"]:
        print(f"- {attribute}")
