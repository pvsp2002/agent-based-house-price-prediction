# Agent-Based House Price Prediction System

## Overview

This project implements an agent-based house price prediction system that combines machine learning models, a Phidata agent, and a Streamlit frontend application.

## Model Training

Multiple machine learning models were trained in a Jupyter Notebook (`.ipynb`). After evaluation, the best-performing model was selected and serialized into a pickle (`.pkl`) file for deployment.

## Pickle Model Integration

The selected model is stored as a pickle file and serves as the core prediction engine. It takes structured input features and outputs predicted house prices.

## Phidata Agent

The pickle model is integrated with a Phidata agent. The agent acts as an intelligent interface that processes user inputs, maps them to model features, and returns predictions.

## Frontend Application

A local Streamlit application is used as the frontend. It provides a user-friendly interface with checkbox-based feature selection, allowing users to input house attributes easily.

## Workflow

1. User selects features in the Streamlit UI.
2. Inputs are sent to the Phidata agent.
3. The agent processes the inputs and invokes the pickle model.
4. The model predicts the house price.
5. The result is returned and displayed in the Streamlit app.

## Technologies Used

- Python
- Scikit-learn
- Pandas
- NumPy
- Streamlit
- Phidata
- Pickle serialization

## Project Setup

### 1) Clone the repository

```bash
git clone <repository-url>
cd <repository-folder>
```

### 2) Install requirements

It is recommended to use a virtual environment first.

```bash
python -m venv .venv
```

Activate it:

On macOS/Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

Then install dependencies:

```bash
pip install -r requirements.txt
```

### 3) Run the application

If the Streamlit app entry file is named `app.py`:

```bash
streamlit run app.py
```

If your main file has a different name, replace `app.py` with the correct filename.

## Notes

- Ensure the trained pickle model file is available in the project directory or the path expected by the application.
- Make sure the feature names used in the Streamlit interface match the features expected by the model.

## Conclusion

This system demonstrates an end-to-end machine learning deployment pipeline combining model training, agent-based orchestration, and interactive frontend visualization.
