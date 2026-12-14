
import pandas as pd
from sklearn.model_selection import train_test_split


def load_and_split_data():

    # Step 1: Load cleaned dataset
    df = pd.read_csv("dataset/cleaned_engine_data.csv")

    # Step 2: Separate features and labels
    X = df.drop(columns=["Engine Condition"])
    y = df["Engine Condition"]

    # Step 3: Split training and testing data
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # Step 4: Return the separated datasets
    return X_train, X_test, y_train, y_test


if __name__ == "__main__":

    X_train, X_test, y_train, y_test = load_and_split_data()

    print("Training features shape:", X_train.shape)
    print("Testing features shape:", X_test.shape)

    print("Training labels shape:", y_train.shape)
    print("Testing labels shape:", y_test.shape)

    print("\nTraining class distribution:")
    print(y_train.value_counts())

    print("\nTesting class distribution:")
    print(y_test.value_counts())

    print("\nFirst five training records:")
    print(X_train.head())

    print("\nData splitting completed successfully!")
