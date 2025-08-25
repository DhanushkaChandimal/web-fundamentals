import json

# Example JSON string
person = '''
{
    "name": "John",
    "age": 30,
    "skills": ["Python", "Data Analysis"]
}
'''

# Parse JSON string into a Python dictionary
data = json.loads(person)

# Access specific fields
name = data['name']
skills = data['skills']

print(f'Name: {name}, Skills: {skills}')
print(person)
print(data)
print("==============================")


# Python dictionary
person_data = {
    "name": "John",
    "age": 30,
    "is_student": False
}

# Convert Python dictionary to JSON string
person_json = json.dumps(person_data)

print(person_json)