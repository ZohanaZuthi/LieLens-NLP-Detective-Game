# game_data.py

crime_story = """
A rare diamond was stolen from the university lab at 9 PM.
Five people were inside the building. One of them is lying.
"""

suspects = {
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
}

true_mafia = "Sami"