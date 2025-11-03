# 🏈 NFL Game Predictor

**An end-to-end data science project** that predicts the outcome of NFL games using historical play-by-play and team performance data.  
This notebook demonstrates data preparation, feature engineering, and machine-learning modeling with a focus on real-world predictive analytics.

---

## 📊 Project Overview

The goal of this project is to build a **logistic regression model** capable of predicting the winner of upcoming NFL games.  
The model uses cleaned datasets from the 2022 and 2023 NFL seasons and leverages key features such as scoring trends, offensive efficiency, and recent performance metrics.

**Core steps include:**
1. Loading and cleaning historical play-by-play data from CSVs  
2. Merging datasets across seasons to build a unified training set  
3. Creating feature variables representing team strengths and game contexts  
4. Training a logistic regression model using `scikit-learn`  
5. Evaluating model accuracy through cross-validation  
6. Predicting outcomes for scheduled future matchups

---

## 🧠 Techniques & Tools

| Category | Technologies Used |
|-----------|------------------|
| **Language** | Python |
| **Libraries** | `pandas`, `numpy`, `scikit-learn`, `requests`, `matplotlib` |
| **Modeling** | Logistic Regression, Cross-Validation |
| **Data Source** | ESPN API (via Colab) and CSV datasets (2022–2023) |
| **Environment** | Google Colab, GitHub |

---

## 📈 Week 12 Prediction Results (2023 NFL Season)

The model generated win probabilities for all **16 games** in Week 12 of the 2023 NFL season.  
It correctly predicted **12 out of 16** matchups (75% accuracy).

| Home | Visitor | Home Win Probability |
|------|----------|----------------------|
| MIN | CHI | 0.9576 |
| PHI | BUF | 0.7815 |
| TEN | CAR | 0.7582 |
| CIN | PIT | 0.7390 |
| DET | GB | 0.7338 |
| DAL | WAS | 0.7324 |
| NYG | NE | 0.6864 |
| IND | TB | 0.5609 |
| ATL | NO | 0.5054 |
| NYJ | MIA | 0.4075 |
| ARI | LA | 0.3873 |
| SEA | SF | 0.3748 |
| LAC | BAL | 0.3360 |
| HOU | JAX | 0.2940 |
| DEN | CLE | 0.2740 |
| LV | KC | 0.1626 |

**Model Accuracy:** `12 / 16 = 75%`  
**Top Prediction:** Minnesota Vikings over Chicago Bears (95.8% confidence)

---

## 🧰 Setup & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/nfl_predictor.git
   cd nfl_predictor
   ```
2. Open the notebook in Colab:
   - Upload `NFL_Game_Predictor.ipynb` to your Google Drive
   - Run all cells (data downloads automatically)
3. View model results and predictions at the bottom of the notebook.

---

## 📄 Repository Structure

```
nfl_predictor/
│
├── NFL_Game_Predictor.ipynb   # Main Colab notebook
├── data/
│   ├── nfl_play_by_play_2022.csv
│   ├── nfl_play_by_play_2023.csv
│   └── upcoming_schedule.csv
├── README.md
└── requirements.txt (optional)
```

---

## 💡 Future Improvements

- Add **advanced models** (Random Forest, XGBoost)
- Integrate **live odds and betting line** data
- Visualize team performance trends over time
- Automate weekly predictions with GitHub Actions

---

## 👨‍💻 Author

**Jimmy Conti**  
University of Maryland — B.S. Computer Science, Business Minor  
📍 Data Science | Machine Learning | Sports Analytics  
📫 [LinkedIn](https://www.linkedin.com) • [GitHub](https://github.com/yourusername)

---

### ⭐️ If you found this project interesting, consider starring the repo!
