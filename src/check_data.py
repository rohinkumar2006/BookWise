
import pandas as pd

# Load the Goodreads dataset
books = pd.read_csv("data/goodreads_data.csv")

# Remove unnecessary index columns
books = books.loc[:, ~books.columns.str.contains("^Unnamed")]

# Display dataset information
print("\nDATASET SUCCESSFULLY LOADED!")

print("\nColumn names:")
print(books.columns.tolist())

print("\nFirst 5 books:")
print(books.head())

print("\nDataset size:")
print(books.shape)

print("\nMissing values:")
print(books.isnull().sum())
