
def average_salary(df):
    print("\n Average Salary")
    print(df["Salary"].mean())



def highest_salary(df):
    print("\nHighest Salary")
    print(df["Salary"].max())

def lowest_salary(df):
    print(df["Salary"].min())

def department_salary(df):
    print("\n Average salary by department")
    print(df.groupby("Department")["Salary"].mean())

def city_salary(df):
    print("\n Average salary by city")
    print(df.groupby("City")["Salary"].mean())

def gender_salary(df):
    print("\n Average salary by gender")
    print(df.groupby("Gender")["Salary"].mean())

def education_salary(df):
    print("\n Average salary by education")
    print(df.groupby("Education")["Salary"].mean())

def performance_count(df):
    print("\nPerformance count")
    print(df["Performance"].value_counts())

def work_mode_count(df):
    print("\n Work mode count")
    print(df["Work_Mode"].value_counts())

def top_5_salary(df):
    print("\nTop 5 salary")
    print(df.nlargest(5,"Salary"))

def bottom_5_salary(df):
    print("\nBottom 5 Lowest paid Employeess")
    print(df.nsmallest(5,"Salary"))
