# 🎵 Applied AI Music Recommendation System

## 1. Original Project (Module 3: Music Recommender Simulation)

This project was originally built as a simple content-based music recommender system. It used a small dataset of songs and ranked them based on user preferences such as genre, mood, and energy level. The original goal was to demonstrate how basic recommendation systems work by implementing a rule-based scoring algorithm. It served as a learning exercise to understand how features of items can be matched to user preferences.

---

## 2. Project Summary (Final System)

This project extends the original music recommender into a Retrieval-Augmented Recommendation (RAG) system. Instead of scoring all songs directly, the system first retrieves relevant songs from the dataset based on user preferences, and then ranks them using a scoring function.
This makes the system more efficient, structured, and closer to real-world AI recommendation pipelines used in platforms like Spotify or YouTube.

---

## 3. Architecture Overview

The system follows a RAG-inspired pipeline:

- User Input: User provides mood, genre, and energy preferences
- Retriever Layer: Filters relevant songs from the dataset
- Scoring Engine: Evaluates how well each song matches the user profile
- Ranking System: Sorts songs based on score
- Explanation Generator: Produces human-readable reasoning for recommendations
- Testing Layer: Validates system behavior using automated tests (pytest)
- Evaluation Layer: Human review through CLI outputs and logs

### System Flow:

User Input → Retrieval → Scoring → Ranking → Output → Evaluation (Human + Tests)

---

## 4. Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/VishwaA3/applied-ai-system-project.git
cd applied-ai-system-project
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the system
```bash
python -m src.main
```

### 4. Run the tests
```bash
pytest
```


## 5. Sample Interactions

### Example 1: High-Energy Pop

**Command:**
```bash
python -m src.main
```

**Output:**
Loading songs from data/songs.csv...
Loaded songs: 16

==================================================
PROFILE: High-Energy Pop
==================================================
[DEBUG] Retrieved 3 songs from dataset

Top recommendations:

Sunrise City — Neon Echo
Score: 3.84
Reasons: genre match (+1.0) | mood match (+1.0) | energy similarity (+1.84)
----------------------------------------
Gym Hero — Max Pulse
Score: 2.94
Reasons: genre match (+1.0) | energy similarity (+1.94)
----------------------------------------
Rooftop Lights — Indigo Parade
Score: 2.72
Reasons: mood match (+1.0) | energy similarity (+1.72)
----------------------------------------

==================================================
PROFILE: Chill Lofi
==================================================
[DEBUG] Retrieved 4 songs from dataset

Top recommendations:

Library Rain — Paper Lanterns
Score: 3.90
Reasons: genre match (+1.0) | mood match (+1.0) | energy similarity (+1.90)
----------------------------------------
Midnight Coding — LoRoom
Score: 3.76
Reasons: genre match (+1.0) | mood match (+1.0) | energy similarity (+1.76)
----------------------------------------
Spacewalk Thoughts — Orbit Bloom
Score: 2.96
Reasons: mood match (+1.0) | energy similarity (+1.96)
----------------------------------------
Focus Flow — LoRoom
Score: 2.80
Reasons: genre match (+1.0) | energy similarity (+1.80)
----------------------------------------

==================================================
PROFILE: Deep Intense Rock
==================================================
[DEBUG] Retrieved 2 songs from dataset

Top recommendations:

Storm Runner — Voltline
Score: 3.92
Reasons: genre match (+1.0) | mood match (+1.0) | energy similarity (+1.92)
----------------------------------------
Gym Hero — Max Pulse
Score: 2.96
Reasons: mood match (+1.0) | energy similarity (+1.96)
----------------------------------------


## 6. Design Decisions

This system uses a rule-based scoring approach combined with a retrieval step instead of a machine learning model. I chose this design because it is easier to interpret and debug compared to black-box models.
The retrieval step reduces the number of songs before scoring, improving efficiency and simulating a RAG-style architecture.

### Trade-offs:
- Simpler and more interpretable, but less powerful than ML models
- Works well on small datasets, but does not scale to real-world music catalogs
- Feature weights must be manually tuned instead of learned automatically


## 7. Testing Summary

The system was tested using automated unit tests (pytest) and manual CLI evaluation.
- 2 unit tests were written to validate recommendation ordering and explanation output
- All tests passed successfully (2/2 passing)
- Manual testing using different user profiles confirmed that ranking changes based on preferences
The system behaves consistently for clear input profiles, but may show reduced accuracy in edge cases due to its rule-based scoring approach.


## 8. Reflection and Ethics

This system has several limitations and biases. It relies on a small, manually created dataset, which means it cannot represent the full diversity of real music preferences. It may also over-prioritize certain features like energy or genre depending on how the scoring weights are set, which can lead to biased recommendations. This AI could be misused if it were scaled without proper safeguards, for example by reinforcing narrow music tastes or limiting user exposure to diverse content. This could be prevented by adding diversity constraints, expanding the dataset, and allowing users to adjust recommendation parameters.
What surprised me while testing the system was how small changes in scoring weights significantly affected the ranking of songs. Even minor adjustments could completely change the top recommendations, showing how sensitive rule-based systems are. During this project, AI tools helped me by suggesting improvements to my scoring logic and debugging issues in my code structure. However, one flawed suggestion was overcomplicating the recommendation logic with unnecessary features that did not improve results and made the system harder to interpret.


## 9. Presentation and Portfolio

### GitHub Repository
The full source code for this project is available here:  
https://github.com/VishwaA3/applied-ai-system-project

### Reflection (What this project says about me as an AI engineer)
This project shows that I can design and implement a complete AI system from scratch, including data processing, scoring logic, testing, and evaluation. It demonstrates my ability to take a simple rule-based idea and extend it into a more structured AI pipeline with retrieval and ranking components. It also shows that I understand how to evaluate system behavior, identify limitations, and improve reliability through testing and iteration.

### Video Walkthrough
A full system demonstration video is included here:  
[[Music Rec Walkthrough](https://youtu.be/xOMKaLHITSk?si=WyIGInmxZTvj7tEv)]