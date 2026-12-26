
import pandas as pd

# 1. Load the original dataset
books = pd.read_csv("data/goodreads_data.csv")

print("Original dataset:", books.shape)

# 2. Remove unnecessary index columns
books = books.loc[
    :, ~books.columns.str.contains("^Unnamed")
]

# 3. Remove rows without book titles or authors
books = books.dropna(subset=["Book", "Author"])

# 4. Clean text columns
text_columns = ["Book", "Author", "Description", "Genres"]

for column in text_columns:
    books[column] = books[column].fillna("").astype(str)
    books[column] = books[column].str.strip()

# 5. Remove duplicate books
books = books.drop_duplicates(
    subset=["Book", "Author"]
)

# 6. Convert ratings into numbers
books["Avg_Rating"] = pd.to_numeric(
    books["Avg_Rating"], errors="coerce"
)

books["Num_Ratings"] = pd.to_numeric(
    books["Num_Ratings"], errors="coerce"
)

# 7. Save cleaned dataset
books.to_csv(
    "data/cleaned_books.csv",
    index=False
)

# 8. Display results
print("\nDATA CLEANING COMPLETED!")

print("Cleaned dataset:", books.shape)

print("\nMissing values:")
print(books.isnull().sum())

print("\nSample cleaned books:")
print(
    books[["Book", "Author", "Genres", "Avg_Rating"]].head()
)

print("\nSaved to data/cleaned_books.csv")
