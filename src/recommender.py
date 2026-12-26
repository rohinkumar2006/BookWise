
import pandas as pd
import ast
import re
import math
from collections import Counter, defaultdict


# 1. Load cleaned dataset
books = pd.read_csv("data/cleaned_books.csv")


# 2. Convert genre strings into Python lists
def parse_genres(genre_text):
    try:
        result = ast.literal_eval(genre_text)

        if isinstance(result, list):
            return [str(g).strip().lower() for g in result]

    except (ValueError, SyntaxError):
        pass

    return []


books["Genre_List"] = books["Genres"].apply(parse_genres)


# 3. Prepare text features
books["Description"] = books["Description"].fillna("")

books["Features"] = (
    books["Genres"].fillna("") + " " +
    books["Description"].fillna("")
)


# 4. Tokenize text
stop_words = {
    "the", "is", "and", "a", "an", "of", "to", "in",
    "for", "on", "with", "by", "this", "that", "it",
    "as", "at", "be", "are", "was", "were", "from"
}


def tokenize(text):
    words = re.findall(r"\b[a-zA-Z]+\b", str(text).lower())
    return [word for word in words if word not in stop_words]


# 5. Build vocabulary and calculate IDF
documents = [
    tokenize(text) for text in books["Features"]
]

document_frequency = defaultdict(int)

for document in documents:
    for word in set(document):
        document_frequency[word] += 1

total_documents = len(documents)

idf = {
    word: math.log(
        (1 + total_documents) / (1 + frequency)
    ) + 1
    for word, frequency in document_frequency.items()
}


# 6. Convert documents into TF-IDF vectors
def create_vector(words):
    counts = Counter(words)
    vector = {}

    for word, count in counts.items():
        if word in idf:
            tf = 1 + math.log(count)
            vector[word] = tf * idf[word]

    magnitude = math.sqrt(sum(value ** 2 for value in vector.values()))

    if magnitude:
        vector = {
            word: value / magnitude
            for word, value in vector.items()
        }

    return vector


book_vectors = [
    create_vector(document) for document in documents
]


# 7. Calculate cosine similarity
def cosine_similarity(vector1, vector2):
    return sum(
        value * vector2.get(word, 0)
        for word, value in vector1.items()
    )


# 8. Recommendation function
def recommend_books(selected_genres, preferred_author=None, top_n=5):

    selected_genres = [
        genre.strip().lower()
        for genre in selected_genres
    ]

    if not selected_genres:
        return pd.DataFrame()

    user_words = tokenize(" ".join(selected_genres))
    user_vector = create_vector(user_words)

    similarity_scores = [
        cosine_similarity(user_vector, vector)
        for vector in book_vectors
    ]

    genre_scores = books["Genre_List"].apply(
        lambda genres:
        len(set(selected_genres) & set(genres))
        / len(selected_genres)
    ).values

    final_scores = [
        0.7 * similarity + 0.3 * genre
        for similarity, genre in zip(
            similarity_scores, genre_scores
        )
    ]

    author_matches = [False] * len(books)

    if preferred_author and preferred_author.strip():

        author_matches = (
            books["Author"]
            .fillna("")
            .str.strip()
            .str.casefold()
            .eq(preferred_author.strip().casefold())
            .tolist()
        )

        final_scores = [
            score + (0.10 if match else 0)
            for score, match in zip(
                final_scores, author_matches
            )
        ]

    results = books.copy()

    results["Similarity"] = similarity_scores
    results["Score"] = final_scores
    results["Author_Match"] = author_matches

    results = results[results["Score"] > 0]

    results = results.sort_values(
        by="Score",
        ascending=False
    )

    return results[
        [
            "Book",
            "Author",
            "Genres",
            "Avg_Rating",
            "Description",
            "URL",
            "Score"
        ]
    ].head(top_n)


# 9. Test the recommendation system
if __name__ == "__main__":

    recommendations = recommend_books(
        selected_genres=["Fantasy", "Mystery"],
        preferred_author=None,
        top_n=5
    )

    print("\nYOUR BOOK RECOMMENDATIONS:\n")

    if recommendations.empty:
        print("No recommendations found.")
    else:
        print(
            recommendations[
                ["Book", "Author", "Genres", "Score"]
            ].to_string(index=False)
        )
