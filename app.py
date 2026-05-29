import streamlit as st
import pandas as pd

from nlp_engine import analyze_suspect
from chatbot_engine import generate_next_case


default_case = {
    "crime_story": """
    A rare diamond was stolen from the university lab at 9 PM.
    Five people were inside the building. One of them is lying.
    """,
    "suspects": {
        "Rafi": [
            "I was at home all night. I did not meet anyone.",
            "Maybe I went outside for a short walk."
        ],
        "Nila": [
            "I was studying in my room.",
            "I heard someone running near the gate."
        ],
        "Sami": [
            "I was with Rafi at 9 PM.",
            "Actually I don't clearly remember the time."
        ],
        "Tania": [
            "I was in the library reading notes.",
            "I saw Sami near the lab around 9 PM."
        ],
        "Jubayer": [
            "I was fixing my laptop in the classroom.",
            "I did not see anyone suspicious."
        ]
    },
    "true_mafia": "Sami"
}


if "case" not in st.session_state:
    st.session_state.case = default_case

if "round" not in st.session_state:
    st.session_state.round = 1


st.title("🕵️ NLP Mafia Detective Game")

st.subheader(f"Round {st.session_state.round}")

case = st.session_state.case

st.write(case["crime_story"])

results = {}

st.header("Interview Suspects")

for name, statements in case["suspects"].items():
    with st.expander(f"Suspect: {name}"):
        for statement in statements:
            st.write("🗣️", statement)

        analysis = analyze_suspect(statements)
        results[name] = analysis

        st.write("Suspicion Score:", analysis["suspicion_score"])


st.header("Suspicion Ranking")

df = pd.DataFrame(results).T
df = df.sort_values("suspicion_score", ascending=False)

st.dataframe(df)
st.bar_chart(df["suspicion_score"])

guess = st.selectbox(
    "Who do you think is the mafia?",
    list(case["suspects"].keys())
)

if st.button("Submit Guess"):
    true_mafia = case["true_mafia"]

    if guess == true_mafia:
        st.success("Correct! You solved the case.")
        result_text = f"The player guessed correctly. Mafia was {true_mafia}."
    else:
        st.error(f"Wrong! The real mafia was {true_mafia}.")
        result_text = f"The player guessed {guess}, but mafia was {true_mafia}."

    with st.spinner("Generating next mystery..."):
        new_case = generate_next_case(result_text)

    st.session_state.case = new_case
    st.session_state.round += 1

    st.rerun()