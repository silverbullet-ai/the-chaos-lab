import json
from pathlib import Path

import joblib
import streamlit as st

from sklearn.metrics.pairwise import cosine_similarity

from modules.personality import PersonalityEngine
from modules.chaos import ChaosEngine
from modules.response_generator import ResponseGenerator
from modules.session_memory import SessionMemory


# --------------------------------------------------
# 1. Define project paths and thresholds
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "data" / "intents.json"
MODEL_PATH = BASE_DIR / "models" / "intent_classifier.joblib"

CONFIDENCE_THRESHOLD = 0.20
SIMILARITY_THRESHOLD = 0.15
COVERAGE_THRESHOLD = 0.50


# --------------------------------------------------
# 2. Load application resources
# --------------------------------------------------

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


@st.cache_data
def load_intents():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


# --------------------------------------------------
# 3. Initialise Streamlit session
# --------------------------------------------------

def initialise_session():

    if "personality_engine" not in st.session_state:
        st.session_state.personality_engine = PersonalityEngine()

    if "chaos_engine" not in st.session_state:
        st.session_state.chaos_engine = ChaosEngine()

    if "session_memory" not in st.session_state:
        st.session_state.session_memory = SessionMemory()

    if "conversation" not in st.session_state:
        st.session_state.conversation = []

    if "last_personality" not in st.session_state:
        st.session_state.last_personality = "genius"

    if "last_chaos" not in st.session_state:
        st.session_state.last_chaos = 0


# --------------------------------------------------
# 4. Calculate vocabulary coverage
# --------------------------------------------------

def calculate_vocabulary_coverage(user_message, vectorizer):

    words = user_message.lower().split()

    if not words:
        return 0.0

    vocabulary = vectorizer.vocabulary_

    known_words = sum(
        1 for word in words
        if word in vocabulary
    )

    return known_words / len(words)


# --------------------------------------------------
# 5. Generate DUM-E response
# --------------------------------------------------

def generate_dum_e_response(user_message, model, generator):

    # ----------------------------------------------
    # Predict intent and calculate confidence
    # ----------------------------------------------

    probabilities = model.predict_proba([user_message])[0]

    predicted_index = probabilities.argmax()

    intent = model.classes_[predicted_index]
    confidence = probabilities[predicted_index]

    # ----------------------------------------------
    # Calculate similarity with training patterns
    # ----------------------------------------------

    training_patterns = [
        pattern
        for item in generator.intents.get("intents", [])
        for pattern in item.get("patterns", [])
    ]

    vectorizer = model.named_steps["tfidf"]

    training_vectors = vectorizer.transform(training_patterns)

    user_vector = vectorizer.transform([user_message])

    similarities = cosine_similarity(
        user_vector,
        training_vectors
    )[0]

    similarity = similarities.max() if len(similarities) else 0.0

    # ----------------------------------------------
    # Calculate vocabulary coverage
    # ----------------------------------------------

    vocabulary_coverage = calculate_vocabulary_coverage(
        user_message,
        vectorizer
    )

    # ----------------------------------------------
    # Display diagnostic information
    # ----------------------------------------------

    print(f"\nUser Message: {user_message}")
    print(f"Predicted Intent: {intent}")

    print(
        f"Confidence: {confidence:.4f} "
        f"({confidence:.2%})"
    )

    print(
        f"Similarity: {similarity:.4f} "
        f"({similarity:.2%})"
    )

    print(
        f"Vocabulary Coverage: {vocabulary_coverage:.4f} "
        f"({vocabulary_coverage:.2%})"
    )

    print(f"Confidence Threshold: {CONFIDENCE_THRESHOLD:.2%}")
    print(f"Similarity Threshold: {SIMILARITY_THRESHOLD:.2%}")
    print(f"Coverage Threshold: {COVERAGE_THRESHOLD:.2%}")

    print("-" * 50)

    # ----------------------------------------------
    # Check unknown intent
    # ----------------------------------------------

    is_low_confidence = confidence < CONFIDENCE_THRESHOLD

    is_low_similarity = similarity < SIMILARITY_THRESHOLD

    is_low_coverage = vocabulary_coverage < COVERAGE_THRESHOLD

    is_unknown = is_low_confidence and (
        is_low_similarity or is_low_coverage
    )

    if is_unknown:

        response = (
            "I have absolutely no idea what you just said. "
            "Could you try speaking human again?"
        )

    else:

        # ------------------------------------------
        # Select personality
        # ------------------------------------------

        personality_engine = st.session_state.personality_engine

        personality = personality_engine.select_state().value

        # ------------------------------------------
        # Generate chaos
        # ------------------------------------------

        chaos_engine = st.session_state.chaos_engine

        chaos_level = chaos_engine.generate_chaos()

        # ------------------------------------------
        # Generate response
        # ------------------------------------------

        response = generator.generate_response(
            intent,
            personality,
            chaos_level
        )

        st.session_state.last_personality = personality

        st.session_state.last_chaos = chaos_level

    # ----------------------------------------------
    # Update session memory
    # ----------------------------------------------

    memory = st.session_state.session_memory

    memory.add_message("user", user_message)

    memory.add_message("dum-e", response)

    # ----------------------------------------------
    # Update conversation history
    # ----------------------------------------------

    st.session_state.conversation.append(
        {"role": "user", "content": user_message}
    )

    st.session_state.conversation.append(
        {"role": "assistant", "content": response}
    )

    return response


# --------------------------------------------------
# 6. Main application
# --------------------------------------------------

def main():

    st.set_page_config(
        page_title="DUM-E | The Chaos Lab",
        page_icon="🤖",
        layout="centered"
    )

    st.title("🤖 DUM-E")

    st.caption(
        "Digitally Unqualified Machine Entity | "
        "An artificially unintelligent AI."
    )

    # ----------------------------------------------
    # Check required files
    # ----------------------------------------------

    if not MODEL_PATH.exists():

        st.error(
            "Artificial brain not found. "
            "Run train.py before starting DUM-E."
        )

        st.stop()

    if not DATA_PATH.exists():

        st.error("Intent dataset not found.")

        st.stop()

    # ----------------------------------------------
    # Load resources
    # ----------------------------------------------

    model = load_model()

    intents = load_intents()

    generator = ResponseGenerator(intents)

    # ----------------------------------------------
    # Initialise session
    # ----------------------------------------------

    initialise_session()

    # ----------------------------------------------
    # Sidebar
    # ----------------------------------------------

    with st.sidebar:

        st.header("🧪 Laboratory Monitor")

        st.subheader("Personality")

        st.info(
            st.session_state.last_personality.upper()
        )

        st.subheader("Chaos Level")

        chaos_level = st.session_state.last_chaos

        st.progress(chaos_level / 100)

        st.write(f"{chaos_level}/100")

        st.divider()

        if st.button(
            "🗑️ Clear Conversation",
            use_container_width=True
        ):

            st.session_state.conversation = []

            st.session_state.session_memory.clear_memory()

            st.session_state.last_personality = "genius"

            st.session_state.last_chaos = 0

            st.rerun()

        st.caption(
            "Powered by questionable engineering decisions."
        )

    # ----------------------------------------------
    # Welcome message
    # ----------------------------------------------

    if not st.session_state.conversation:

        st.markdown(
            """
            ### Welcome to the laboratory!

            I am DUM-E. Your artificially unintelligent assistant.

            Go ahead. Talk to me. I dare you.
            """
        )

    # ----------------------------------------------
    # Display conversation
    # ----------------------------------------------

    for message in st.session_state.conversation:

        with st.chat_message(message["role"]):

            st.write(message["content"])

    # ----------------------------------------------
    # Chat input
    # ----------------------------------------------

    user_message = st.chat_input(
        "Say something to DUM-E..."
    )

    if user_message:

        with st.chat_message("user"):

            st.write(user_message)

        response = generate_dum_e_response(
            user_message,
            model,
            generator
        )

        with st.chat_message("assistant"):

            st.write(response)


# --------------------------------------------------
# 7. Entry point
# --------------------------------------------------

if __name__ == "__main__":
    main()
