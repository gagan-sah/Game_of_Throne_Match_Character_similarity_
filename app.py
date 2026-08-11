import streamlit as st
import pandas as pd
import joblib
import os

# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="ThroneMatch",
    page_icon="👑",
    layout="centered"
)

# -----------------------------
# App Title
# -----------------------------

st.title("👑 ThroneMatch")

st.subheader("Game of Thrones Character Similarity")

st.write(
    "Find the Game of Thrones character whose "
    "dialogue pattern is most similar to your selected character."
)

# -----------------------------
# Load Model Files
# -----------------------------

similarity_matrix = joblib.load(
    "model/similarity_matrix.pkl"
)

character_documents = pd.read_pickle(
    "model/character_documents.pkl"
)

st.success("Model loaded successfully! ✅")

# -----------------------------
# Character List
# -----------------------------

characters = character_documents["character"].tolist()

# -----------------------------
# Character Images
# -----------------------------

character_images = {
    "Tyrion Lannister": "image/tyrion_lannister.jpg",
    "Cersei Lannister": "image/cersei_lannister.jpg",
    "Tywin Lannister": "image/tywin_lannister.jpg",
    "Jon Snow": "image/jon_snow.jpg",
    "Daenerys Targaryen": "image/daenerys_targaryen.jpg",
    "Arya Stark": "image/arya_stark.jpg",
    "Sansa Stark": "image/sansa_stark.jpg",
    "Bran Stark": "image/bran_stark.jpg",
    "Ned Stark": "image/ned_stark.jpg",
    "Jaime Lannister": "image/jaime_lannister.jpg",
    "Joffrey Baratheon": "image/joffrey_baratheon.jpg",
    "Robb Stark": "image/robb_stark.jpg",
    "Theon Greyjoy": "image/theon_greyjoy.jpg",
    "Samwell Tarly": "image/samwell_tarly.jpg",
    "Lord Varys": "image/lord_varys.jpg",
    "Petyr Baelish": "image/petyr_baelish.jpg",
    "Brienne of Tarth": "image/brienne_of_tarth.jpg",
    "Sandor Clegane": "image/sandor_clegane.jpg",
    "Gregor Clegane": "image/gregor_clegane.jpg",
    "Davos Seaworth": "image/davos_seaworth.jpg",
    "Melisandre": "image/melisandre.jpg",
    "Tormund Giantsbane": "image/tormund_giantsbane.jpg",
    "Gendry": "image/gendry.jpg"
}

# -----------------------------
# Character Selection
# -----------------------------

selected_character = st.selectbox(
    "👤 Select a Game of Thrones character:",
    characters
)

# -----------------------------
# Find Similar Character
# -----------------------------

if st.button("🔍 Find Most Similar Character"):

    # Find selected character index
    character_index = character_documents[
        character_documents["character"] == selected_character
    ].index[0]

    # Get similarity scores
    scores = similarity_matrix[character_index]

    # Create results DataFrame
    results = pd.DataFrame({
        "character": characters,
        "similarity": scores
    })

    # Remove selected character itself
    results = results[
        results["character"] != selected_character
    ]

    # Find highest similarity
    best_match = results.loc[
        results["similarity"].idxmax()
    ]

    # Get matched character
    matched_character = best_match["character"]

    # Get similarity score
    similarity_score = best_match["similarity"]

    # -----------------------------
    # Display Result
    # -----------------------------

    st.success(
        f"Most Similar Character: {matched_character}"
    )

    # -----------------------------
    # Display Two Character Photos
    # -----------------------------

    col1, col2 = st.columns(2)

    # Selected Character
    with col1:

        st.subheader("👤 Selected Character")

        image_path = character_images.get(selected_character)

        if image_path and os.path.exists(image_path):

            st.image(
                image_path,
                caption=selected_character,
                width=300
            )

        else:

            st.warning(
                f"Photo not found for {selected_character}"
            )

    # Most Similar Character
    with col2:

        st.subheader("🎯 Most Similar Character")

        image_path = character_images.get(matched_character)

        if image_path and os.path.exists(image_path):

            st.image(
                image_path,
                caption=matched_character,
                width=300
            )

        else:

            st.warning(
                f"Photo not found for {matched_character}"
            )

    # -----------------------------
    # Similarity Score
    # -----------------------------

    st.metric(
        "Similarity Score",
        f"{similarity_score * 100:.2f}%"
    )