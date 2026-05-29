# LieLens: NLP Mafia Detective Game

LieLens is an interactive NLP-based detective game where the player interviews suspects, analyzes their statements, and tries to identify the mafia/liar.

The game uses:

- NLP-based suspicion scoring
- uncertainty word detection
- contradiction detection
- Streamlit UI
- Local LLM support through LM Studio

## Features

- Interactive suspect interviews
- Suspicion score calculation
- Suspicion ranking table
- Bar chart visualization
- Guess submission system
- Local AI chatbot generates new mystery cases
- Works with LM Studio local server

## Tech Stack

- Python
- Streamlit
- Pandas
- OpenAI Python SDK
- LM Studio local LLM
- Llama 3.2 3B Instruct

## Project Structure

```text
nlp_detective_game/
│
├── app.py
├── game_data.py
├── nlp_engine.py
├── chatbot_engine.py
├── requirements.txt
└── README.md
```

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## LM Studio Setup

1. Open LM Studio.
2. Download or load this model:

```text
llama-3.2-3b-instruct
```

3. Go to Developer / Local Server.
4. Start the server.

Server should run at:

```text
http://localhost:1234/v1
```

## Run the App

```bash
streamlit run app.py
```

## How the Game Works

1. A crime story is shown.
2. The player reads suspect statements.
3. NLP engine analyzes each suspect.
4. The system shows suspicion scores.
5. The player guesses the mafia.
6. The chatbot generates the next mystery case.

## NLP Logic

The suspicion score is based on:

- uncertainty words
- negative or nervous words
- contradiction patterns
- suspicious language

Example uncertainty words:

```text
maybe, probably, not sure, I think, actually, can't remember
```

## Local LLM Code Example

```python
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio"
)
```

## Model Used

```text
llama-3.2-3b-instruct
```

## Future Improvements

- Chat with each suspect directly
- Add memory for each suspect
- Add difficulty levels
- Add emotion detection
- Add contradiction detection using sentence similarity
- Add case history
- Add leaderboard
- Add voice interrogation
- Add Bangla/Banglish suspect dialogue

## Author

Zuthi

```

```
