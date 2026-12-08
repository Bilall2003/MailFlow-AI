from load import load_clean_data_spam
import numpy as np
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report,accuracy_score,ConfusionMatrixDisplay
from sklearn.model_selection import GridSearchCV,train_test_split
import mlflow
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer 
import matplotlib.pyplot as plt
import joblib

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("Spam-Classifier")



def spam():

    df = load_clean_data_spam()

    X = df["text"]
    Y = df["labels"]

    x_train, x_test, y_train, y_test = train_test_split(
        X, Y, train_size=0.7, random_state=101
    )

    operation1 = Pipeline([
        ("vector", TfidfVectorizer(stop_words="english")),
        ("model", MultinomialNB())
    ])

    para_grid = {
        "vector__max_df": [0.7, 0.85, 0.95, 1.0],
        "vector__min_df": [2, 5, 10],
        "vector__ngram_range": [(1, 1), (1, 2)],
        "model__alpha": [0.1, 0.5, 1.0]
    }

    with mlflow.start_run():

        grid_model = GridSearchCV(
            estimator=operation1,
            param_grid=para_grid,
            cv=5,
            n_jobs=4,
            scoring="accuracy",
            verbose=2,
            error_score="raise"
        )

        grid_model.fit(x_train, y_train)

        pred = grid_model.predict(x_test)

        print("Best parameters:", grid_model.best_params_)
        print("Best score:", grid_model.best_score_)

        report = classification_report(y_test, pred)
        print(report)

        print("Accuracy:", accuracy_score(y_test, pred))

        joblib.dump(
            grid_model.best_estimator_,
            "multi_nomial_3.joblib"
        )

        mlflow.log_params(grid_model.best_params_)
        mlflow.log_metric("Best grid_score", grid_model.best_score_)
        mlflow.log_metric("Accuracy_score", accuracy_score(y_test, pred))

        mlflow.log_text(report, "classification_report.txt")

        fig, ax = plt.subplots(figsize=(10, 6))

        ConfusionMatrixDisplay.from_predictions(
            y_test, pred, ax=ax
        )

        mlflow.log_figure(fig, "confusion_matrix.png")
        plt.close(fig)

        mlflow.sklearn.log_model(
            sk_model=grid_model.best_estimator_,
            name="multi_nomial_3"
        )


if __name__ == "__main__":
    spam()