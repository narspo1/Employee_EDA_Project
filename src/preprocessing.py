import pandas as pd

def dataset_info(df):
    print("\n============First 5 row ===========")
    print(df.head())

    print("\n===========Last 5 rows ============")
    print(df.tail())

    print("\n=============Dataset info ============")
    print(df.info())

    print("\n==========Dataset shape================")
    print(df.shape)

    print("\n==============columns===================")
    print(df.columns)

    print("\n==============Data type===============")
    print(df.dtypes)

    print("\n=============Stastical summery============")
    print(df.describe())

def check_missing_values(df):
    print("\n========================Check missing values==============")
    print(df.isnull().sum())


def check_missing_value(df):
    check_missing_values(df)


def check_duplicates(df):
    print("\n========================Duplicate records==============")
    print(df.duplicated().sum())


def remove_duplicates(df):
    df = df.drop_duplicates()
    return df


def remove_duplicate(df):
    return remove_duplicates(df)

def save_clean_data(df):
    df.to_csv("data/employee_cleaned.csv", index=False)
    print("\nCleaned dataset saved successfully")
