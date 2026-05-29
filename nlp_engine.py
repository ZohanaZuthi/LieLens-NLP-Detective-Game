# nlp_engine.py

uncertain_words = [
    "maybe", "probably", "not sure", "i think",
    "can't remember", "perhaps", "actually",
    "don't clearly remember"
]

negative_words = [
    "afraid", "nervous", "worried", "angry",
    "scared", "panic", "suspicious"
]


def analyze_suspect(statements):
    full_text = " ".join(statements).lower()

    uncertainty_score = 0
    negative_score = 0

    for word in uncertain_words:
        if word in full_text:
            uncertainty_score += 1

    for word in negative_words:
        if word in full_text:
            negative_score += 1

    contradiction_score = 0

    if "all night" in full_text and "went outside" in full_text:
        contradiction_score += 2

    if "did not meet anyone" in full_text and "with" in full_text:
        contradiction_score += 2

    suspicion_score = (
        uncertainty_score * 2
        + negative_score
        + contradiction_score * 3
    )

    return {
        "uncertainty_score": uncertainty_score,
        "negative_score": negative_score,
        "contradiction_score": contradiction_score,
        "suspicion_score": suspicion_score
    }