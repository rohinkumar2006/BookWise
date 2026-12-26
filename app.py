
import streamlit as st
import ast
from src.recommender import recommend_books, books

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="BookWise | Discover Your Next Read",
    page_icon="📚",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background-color: #101827;
    color: #F5F0E6;
}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

h1, h2, h3 {
    color: #E7C77A !important;
}

p, label, .stMarkdown {
    color: #E5E1D8;
}

.hero {
    background: linear-gradient(135deg, #1C2A40, #101827);
    padding: 40px;
    border: 1px solid #A98B50;
    border-radius: 18px;
    margin-bottom: 30px;
}

.hero h1 {
    font-size: 48px;
    margin-bottom: 10px;
}

.hero p {
    font-size: 18px;
    color: #D0C7B5;
}

.book-card {
    background-color: #1C293B;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #34445A;
    margin-bottom: 20px;
}

.book-card h3 {
    color: #E7C77A;
}

div.stButton > button {
    background-color: #C6A45C;
    color: #101827;
    border: none;
    border-radius: 8px;
    font-weight: bold;
    padding: 10px 25px;
}

div.stButton > button:hover {
    background-color: #E7C77A;
    color: #101827;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HERO SECTION ----------------

st.markdown("""
<div class="hero">
    <h1>📚 BookWise</h1>
    <p>Your next favourite book is waiting to be discovered.</p>
    <p>Personalised recommendations powered by Machine Learning.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- GENRE EXTRACTION ----------------

all_genres = sorted({
    genre.title()
    for genre_list in books["Genre_List"]
    for genre in genre_list
})


# ---------------- USER PREFERENCES ----------------

st.header("✨ Find Your Next Read")

selected_genres = st.multiselect(
    "Choose your favourite genres",
    all_genres,
    placeholder="Select one or more genres"
)

author = st.text_input(
    "Preferred author (optional)",
    placeholder="Enter an author's name or leave blank"
)

number = st.selectbox(
    "Number of recommendations",
    [5, 10, 15, 20]
)

st.write("")

# ---------------- RECOMMENDATION BUTTON ----------------

if st.button("🔍 Discover Books", type="primary"):

    if not selected_genres:
        st.warning("Please select at least one genre.")

    else:

        with st.spinner("Finding books you might love..."):

            recommendations = recommend_books(
                selected_genres=selected_genres,
                preferred_author=author.strip() or None,
                top_n=number
            )

        if recommendations.empty:

            st.warning("No matching books found.")

        else:

            st.success(
                f"We found {len(recommendations)} books for you!"
            )

            st.divider()

            st.header("📖 Your Recommendations")

            # Display recommendation cards

            for index, book in recommendations.iterrows():

                genre_list = ast.literal_eval(book["Genres"])

                description = str(book["Description"])

                st.markdown(
                    f"""
                    <div class="book-card">
                        <h3>{book['Book']}</h3>
                        <p>✍️ <b>Author:</b> {book['Author']}</p>
                        <p>🏷️ <b>Genres:</b> {', '.join(g.title() for g in genre_list)}</p>
                        <p>⭐ <b>Average Rating:</b> {book['Avg_Rating']}</p>
                        <p>{description[:400]}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.markdown(
                    f"[📘 Read more on Goodreads]({book['URL']})"
                )

                st.divider()


# ---------------- FOOTER ----------------

st.markdown("""
<div style="text-align:center; padding:25px; color:#AFA58F;">
    <p>BookWise | Discover. Explore. Read.</p>
    <p>Built with Python, Machine Learning and Streamlit</p>
</div>
""", unsafe_allow_html=True)
