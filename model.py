import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score


def train_model():

    # Load Dataset
    df = pd.read_csv("student_data.csv")

    # Input Features
    X = df[["Attendance", "Assignment", "Internal", "Study_Hours"]]

    # Target
    y = df["Final_Marks"]

    # Train Test Split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42
    )

    # Train Model
    model = LinearRegression()
    model.fit(X_train, y_train)

    # Prediction
    predictions = model.predict(X_test)

    # Accuracy
    accuracy = r2_score(y_test, predictions)

    print("=" * 50)
    print("MODEL TRAINED SUCCESSFULLY")
    print("=" * 50)
    print(f"Accuracy : {accuracy * 100:.2f}%")
    print("=" * 50)

    # Save Model
    with open("student_performance_model.pkl", "wb") as file:
        pickle.dump(model, file)

    print("Model saved as student_performance_model.pkl")

    return model, accuracy, df


if __name__ == "__main__":
    train_model()