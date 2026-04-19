Dota 2 AI Scout — Player Evaluation System



A professional-grade player scouting dashboard built on real Dota 2 pro scene data.



────────────────────────────────────────────────────────────────



WHAT IT DOES



This tool helps esports scouts and coaches:

\- Find undervalued players with high efficiency but low GPM

\- Compare players against role averages

\- Get AI-powered verdicts on whether to sign a player



KEY METRICS



Efficiency Score   How well a player converts gold into damage and impact (0-100)

GPM vs League      Player's GPM relative to their league average (>1.0 = above avg)

DMG vs League      Player's hero damage relative to their league average

TrueSkill Rating   Bayesian skill rating based on match outcomes



────────────────────────────────────────────────────────────────



LIVE DEMO



https://drive.google.com/file/d/1obuuip2oP2VD-BLnqyvliHG6ZrLhAmO1/view?usp=sharing



────────────────────────────────────────────────────────────────



EXAMPLE: HIDDEN GEM FOUND



Player 859881158 (Offlane)



Metric               Value     vs Role Avg

Efficiency Score     71.1      +12.3

GPM vs League        1.09      Average

DMG vs League        1.34      Top 6%



Verdict: SIGN. Converts limited farm into exceptional damage. True hidden gem.



────────────────────────────────────────────────────────────────



TECH STACK



Technology    Purpose

DuckDB        ETL on 6+ GB of raw CSV logs

XGBoost       Win prediction model (76% accuracy)

TrueSkill     Bayesian player rating system

Streamlit     Interactive dashboard

Pandas/NumPy  Data processing



────────────────────────────────────────────────────────────────



PROJECT STRUCTURE



dota2-ai-scout/

├── scout\_dashboard.py          Main Streamlit application

├── sample\_data/                Sample data for quick demo

│   ├── player\_efficiency\_sample.parquet

│   └── player\_trueskill\_sample.parquet

├── screenshots/                Dashboard screenshots

│   ├── dashboard\_full.png

│   ├── player\_search.png

│   └── comparison\_chart.png

├── requirements.txt            Python dependencies

└── README.md                   You are here



────────────────────────────────────────────────────────────────



KEY FINDINGS (BUSINESS VALUE)



Early Roshan (before 20 min)

Gives +3% win probability even with equal economy



Efficiency Score vs TrueSkill

Efficiency correlates better with wins (0.225 vs 0.204)



Psychological profiling

Found player who maintains damage output even when team is behind (top 14% of offlaners)



────────────────────────────────────────────────────────────────



HOW TO RUN LOCALLY



1\. Clone the repository

&#x20;  git clone https://github.com/igor-skrylev/dota2-ai-scout.git

&#x20;  cd dota2-ai-scout



2\. Install dependencies

&#x20;  pip install -r requirements.txt



3\. Run the dashboard

&#x20;  streamlit run scout\_dashboard.py



4\. Open your browser at http://localhost:8501



Note: This repository includes sample data (100 players) for quick testing.

The full dataset is 6+ GB and available on Kaggle.



────────────────────────────────────────────────────────────────



MODEL VALIDATION (FULL DATASET)



Cross-validation (5-fold)     76.0% ± 0.8%

Held-out month (2026-04)      80.4%

Different year (2025)         72.8%



Model generalizes across patches and years.



────────────────────────────────────────────────────────────────



AUTHOR



Igor Skrylev

GitHub: https://github.com/igor-skrylev

LinkedIn: https://www.linkedin.com/in/igor-skrylev-a512a0285/



────────────────────────────────────────────────────────────────



LICENSE



MIT License — free to use and adapt.

