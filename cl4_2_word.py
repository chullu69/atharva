# Mapper + Reducer simulation (Word Count)

def mapper(text):
    words = text.split()
    mapped = []
    for w in words:
        mapped.append((w, 1))
    return mapped


def reducer(mapped_data):
    result = {}
    for key, value in mapped_data:
        if key in result:
            result[key] += value
        else:
            result[key] = value
    return result


# Input file content
text = "hadoop is good hadoop is fast"

# MAP PHASE
mapped = mapper(text)

# SHUFFLE + REDUCE PHASE
output = reducer(mapped)

# Print result
for k, v in output.items():
    print(k, v)