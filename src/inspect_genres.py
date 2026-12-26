
import pandas as pd

# Load cleaned dataset
books = pd.read_csv("data/cleaned_books.csv")

# Display the first 10 book genres
print("\nFIRST 10 BOOK GENRES:\n")

for index, row in books.head(10).iterrows():
    print("Book:", row["Book"])
    print("Genre:", row["Genres"])
    print("------------------------")

# Display one book description
print("\nSAMPLE DESCRIPTION:")
print(books.iloc[0]["Description"])
