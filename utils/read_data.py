import csv

def get_login_data():
    with open("utils/test_data.csv", newline='') as file:
        reader = csv.DictReader(file)
        return list(reader)
