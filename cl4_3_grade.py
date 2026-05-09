# -------- MAP PHASE --------
def mapper(data):
    mapped = []
    for line in data:
        parts = line.split(",")
        student_id = parts[0]
        marks = int(parts[2])
        mapped.append((student_id, marks))
    return mapped


# -------- REDUCE PHASE --------
def reducer(mapped_data):
    result = {}

    for student_id, marks in mapped_data:
        if student_id in result:
            result[student_id].append(marks)
        else:
            result[student_id] = [marks]

    final_output = {}

    for student_id, marks_list in result.items():
        avg = sum(marks_list) / len(marks_list)

        if avg >= 90:
            grade = "A"
        elif avg >= 80:
            grade = "B"
        elif avg >= 70:
            grade = "C"
        elif avg >= 60:
            grade = "D"
        else:
            grade = "F"

        final_output[student_id] = grade

    return final_output


# -------- MAIN PROGRAM --------
data = [
    "101,Ram,85",
    "102,Shyam,92",
    "103,Rita,76",
    "104,Amit,60"
]

mapped = mapper(data)
result = reducer(mapped)

# -------- OUTPUT --------
for student, grade in result.items():
    print(student, grade)