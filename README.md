# Child Nutrition Meal Recommendation System

[![Python 3.9](https://img.shields.io/badge/python-3.9-blue.svg)](https://www.python.org/downloads/release/python-390/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Open Source Love](https://badges.frapsoft.com/os/v1/open-source.svg?v=103)](https://github.com/ellerbrock/open-source-badges/)

A sophisticated machine learning system designed to recommend optimal dietary plans for children based on their unique health profiles, including age, weight, allergies, activity levels, and medical conditions.

## 📌 Table of Contents
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Screenshots](#screenshots)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

## ✨ Features
- **Data Preprocessing**: Handles missing values and performs one-hot encoding for categorical lifestyle and medical data.
- **Exploratory Data Analysis (EDA)**: Comprehensive visualization of age, weight distributions, and health correlations.
- **Machine Learning Model**: Utilizes a K-Nearest Neighbors (KNN) algorithm for accurate meal recommendations.
- **Model Persistence**: Saves trained encoders, scalers, and models using `joblib` for low-latency inference.
- **RESTful API**: A Flask-based API endpoint for real-time meal predictions.

## 🛠 Tech Stack
- **Languages**: Python 3.9
- **Libraries**:
  - Data Handling: `Pandas`, `NumPy`
  - Visualization: `Matplotlib`, `Seaborn`
  - Machine Learning: `Scikit-learn`
  - Web Framework: `Flask`
  - Utilities: `Joblib`

## 📂 Project Structure
```text
├── data/
│   ├── meal_recommendations.csv    # Original dataset
│   └── dataset link.txt            # Source reference
├── deploy/
│   ├── api.py                      # Flask API implementation
│   └── (weights will be here)      # Saved model files
├── meel recommendation/            # Project documentation images
│   ├── api/                        # API endpoint previews
│   └── model/                      # Training & EDA visualizations
├── videos/                         # Demo videos
├── weights/                        # Pinned model artifacts
│   ├── knn_model.joblib
│   ├── onehot_encoder.joblib
│   └── standard_scaler.joblib
├── model1.ipynb                    # Initial experimentation
├── model3.ipynb                    # Final model & visualization
└── requirements.txt                # Project dependencies
```

## 🚀 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/MahmouddSalama/meal-recommendations-child-nutrition.git
   cd meal-recommendations-child-nutrition
   ```

2. **Create a virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

### Running the API
To start the Flask server for meal recommendations:
```bash
python deploy/api.py
```
The API will be available at `http://127.0.0.1:5000/recommend`.

### Exploring the Model
Open the Jupyter notebook to see the data analysis and training process:
```bash
jupyter notebook model3.ipynb
```

## 🔌 API Documentation

### Recommend Meal
- **Endpoint**: `/recommend`
- **Method**: `POST`
- **Form Data**:
  | Parameter | Type | Description |
  | :--- | :--- | :--- |
  | `Age` | Int | Child's age |
  | `Weight` | Float | Child's weight in kg |
  | `Allergies` | String | e.g., "Peanuts", "Soy" |
  | `Activity_Levels` | String | "Low", "Moderate", "High" |
  | `Medical_Conditions` | String | e.g., "Asthma", "Anemia" |

## 📊 Screenshots
### Model Visualization
![Data Handling](https://github.com/MahmouddSalama/meal-recommendations-child-nutrition/blob/main/meel%20recommendation/model/data%20handeling.png)

### API Output
![API Endpoint](https://github.com/MahmouddSalama/meal-recommendations-child-nutrition/blob/main/meel%20recommendation/api/api%20endpoint.png)

## 🤝 Contributing
Contributions are what make the open source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License
Distributed under the MIT License. See `LICENSE` for more information.

## ✉️ Contact
**Mahmoud Salama** - [GitHub](https://github.com/MahmouddSalama)

Project Link: [https://github.com/MahmouddSalama/meal-recommendations-child-nutrition](https://github.com/MahmouddSalama/meal-recommendations-child-nutrition)
