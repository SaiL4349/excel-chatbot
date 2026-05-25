import pandas as pd

# Load Excel
df = pd.read_excel("employees.xlsx")

print("Excel Chatbot Started")
print("----------------------")

while True:

    question = input("Ask question: ").lower()

    if question == "exit":
        break

    found = False

    for index, row in df.iterrows():

        employee = str(row["Employee"]).lower()

        if employee in question:

            if "salary" in question:
                print(f"{row['Employee']} salary is {row['Salary']}")
                found = True

            elif "department" in question:
                print(f"{row['Employee']} works in {row['Department']}")
                found = True

            elif "location" in question:
                print(f"{row['Employee']} works in {row['Location']}")
                found = True

    if not found:
        print("Answer not found")