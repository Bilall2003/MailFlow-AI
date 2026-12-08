from load import load_clean_data_priority

from sklearn.linear_model import LogisticRegression
from sklearn.multioutput import MultiOutputClassifier
from sklearn.metrics import (
    classification_report,
    ConfusionMatrixDisplay,
    f1_score,
    make_scorer
)
from sklearn.model_selection import train_test_split, RandomizedSearchCV
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer

import logging
import numpy as np
import matplotlib.pyplot as plt
import mlflow
import mlflow.sklearn
import joblib

import warnings

warnings.filterwarnings(
    "ignore",
    message=".*probability.*deprecated.*",
    category=FutureWarning
)


# Logging configuration
logging.basicConfig(level=logging.INFO)

# MLflow configuration
mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("priority_classifier")

# Load data
df = load_clean_data_priority()

def priority():

    X = df["email_text"]
    Y = df["urgency"]

    # Split data
    x_train, x_test, y_train, y_test = train_test_split(
        X,
        Y,
        test_size=0.3,
        random_state=101
    )

    # Pipeline
    operation = Pipeline([
        ("vector", TfidfVectorizer(
            stop_words="english"
        )),
        ("classifier",LogisticRegression(
                max_iter=5000,
                solver="saga"
            ))
    ])


    # Hyperparameter search space
    para_grid = {
        "vector__min_df": [2, 3, 5, 10, 15, 20],

        "vector__max_df": [0.5, 0.6, 0.7, 0.8],

        "vector__ngram_range": [
            (1, 1),
            (1, 2)
        ],

        "classifier__l1_ratio": [0.0, 1.0],

        "classifier__C": np.logspace(-4, 4, 10)
    }


    random_model = RandomizedSearchCV(
        estimator=operation,
        param_distributions=para_grid,
        n_iter=150,
        cv=5,
        scoring="accuracy",
        n_jobs=4,
        verbose=2
    )


    with mlflow.start_run():

        # Training and hyperparameter tuning
        random_model.fit(x_train, y_train)

        best_model = random_model.best_estimator_

        # Prediction
        pred = best_model.predict(x_test)

        logging.info(f"Best parameters: {random_model.best_params_}")
        logging.info(f"Best CV score: {random_model.best_score_:.4f}")

        # Log hyperparameters
        mlflow.log_params({
            key: str(value)
            for key, value in random_model.best_params_.items()
        })

        mlflow.log_metric(
            "best_cv_score",
            random_model.best_score_
        )

        report = classification_report(y_test,pred)

        logging.info(report)

        mlflow.log_text(report, f"_classification_report.txt")

        # Confusion matrix
        fig, ax = plt.subplots(figsize=(7, 6))

        ConfusionMatrixDisplay.from_predictions(
            y_test,
            pred,
            ax=ax,
            cmap="Blues",
            xticks_rotation=45
        )

        mlflow.log_figure(fig, "confusion_matrix.png")

        plt.close(fig)

        # Save trained model
        joblib.dump(
            best_model,
            "log_reg_1_priority.joblib"
        )

        # Log model in MLflow
        mlflow.sklearn.log_model(
            sk_model=best_model,
            name="logistic_reg_1"
        )

        logging.info("Training and MLflow logging completed.")

if __name__=="__main__":
    obj=priority()