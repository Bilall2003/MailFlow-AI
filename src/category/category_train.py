from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split, RandomizedSearchCV,GridSearchCV
from sklearn.svm import SVC
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.multiclass import OneVsRestClassifier
from sklearn.preprocessing import MultiLabelBinarizer

from sklearn.metrics import (
    classification_report,
    accuracy_score,
    hamming_loss,
    f1_score,
    multilabel_confusion_matrix,
    ConfusionMatrixDisplay
)

from load import load_clean_data_category

import mlflow
import mlflow.sklearn
import joblib
import numpy as np
import matplotlib.pyplot as plt
import logging
import warnings

warnings.filterwarnings(
    "ignore",
    message=".*probability.*deprecated.*",
    category=FutureWarning
)


logging.basicConfig(level=logging.INFO)

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("category_classifier")


def category():

    try:

        # ---------------------------------
        # 1. Load dataset
        # ---------------------------------

        df = load_clean_data_category()

        # ---------------------------------
        # 2. Convert multilabel targets
        # ---------------------------------

        mlb = MultiLabelBinarizer()

        X=df["text"]
        Y = mlb.fit_transform(df["labels"])

        print("Available categories:", mlb.classes_)
        print("Target shape:", Y.shape)

        # ---------------------------------
        # 3. Train test split
        # ---------------------------------

        x_train, x_test, y_train, y_test = train_test_split(
            X,
            Y,
            train_size=0.7,
            random_state=101
        )

        # ---------------------------------
        # 4. Pipeline
        # ---------------------------------

        operation = Pipeline([
            ("vector", TfidfVectorizer(
                stop_words="english"
            )),

            ("model", OneVsRestClassifier(
                SVC(max_iter=5000,probability=True),
                n_jobs=1
                
            ))
        ])

        # ---------------------------------
        # 5. Hyperparameter tuning
        # ---------------------------------

        para_grid = {

        "model__estimator__C": np.logspace(-3, 3, 7),

        "model__estimator__kernel": ["linear","rbf"],

        "model__estimator__gamma": ["scale","auto"],

        "vector__min_df": [2, 3, 5, 10, 15, 20],

        "vector__max_df": [0.5, 0.6, 0.7, 0.8],

        "vector__ngram_range": [
            (1, 1),
            (1, 2)
        ]
    }
        # ---------------------------------
        # 6. RandomizedSearchCV + MLflow
        # ---------------------------------

        with mlflow.start_run():

            random_model = RandomizedSearchCV(

                estimator=operation,

                n_iter=250,

                param_distributions=para_grid,

                cv=5,

                scoring="f1_micro",
                n_jobs=5,

                verbose=2,

                pre_dispatch="2*n_jobs"

            )

            random_model.fit(x_train, y_train)

            # ---------------------------------
            # 7. Predictions
            # ---------------------------------

            pred = random_model.predict(x_test)

            print("\nBest Parameters:")
            print(random_model.best_params_)

            print("\nBest Estimator:")
            print(random_model.best_estimator_)

            print("\nBest CV Score:")
            print(random_model.best_score_)

            # ---------------------------------
            # 8. Evaluation
            # ---------------------------------

            report = classification_report(
                y_test,
                pred,
                target_names=mlb.classes_,
                zero_division=0
            )

            print("\nClassification Report:")
            print(report)

            subset_acc = accuracy_score(y_test, pred)

            hamming = hamming_loss(y_test, pred)

            print("Subset Accuracy:", subset_acc)
            print("Hamming Loss:", hamming)

            # ---------------------------------
            # 9. Save model and encoder
            # ---------------------------------

            best_model = random_model.best_estimator_

            joblib.dump(
                best_model,
                "category_classifier_SVC_randomsearch_1.joblib"
            )

            joblib.dump(
                mlb,
                "label_binarizer.joblib"
            )

            # ---------------------------------
            # 10. MLflow parameter logging
            # ---------------------------------

            mlflow.log_params({
                key: str(value)
                for key, value in random_model.best_params_.items()
            })

            # ---------------------------------
            # 11. MLflow metric logging
            # ---------------------------------

            mlflow.log_metric(
                "best_cv_micro_f1",
                random_model.best_score_
            )

            mlflow.log_metric(
                "subset_accuracy",
                subset_acc
            )

            mlflow.log_metric(
                "hamming_loss",
                hamming
            )

            # ---------------------------------
            # 12. Log classification report
            # ---------------------------------

            mlflow.log_text(
                report,
                "classification_report.txt"
            )

            # ---------------------------------
            # 13. Multilabel confusion matrices
            # ---------------------------------

            cm = multilabel_confusion_matrix(
                y_test,
                pred
            )

            n_classes = len(mlb.classes_)

            cols = 2
            rows = int(np.ceil(n_classes / cols))

            fig, axes = plt.subplots(
                rows,
                cols,
                figsize=(12, 4 * rows)
            )

            axes = np.array(axes).flatten()

            for i, ax in enumerate(axes):

                if i < n_classes:

                    ConfusionMatrixDisplay(
                        confusion_matrix=cm[i],
                        display_labels=["No", "Yes"]
                    ).plot(
                        ax=ax,
                        colorbar=False
                    )

                    ax.set_title(mlb.classes_[i])

                else:
                    ax.axis("off")

            plt.tight_layout()

            mlflow.log_figure(
                fig,
                "multilabels_confusion_matrix.png"
            )

            plt.close(fig)

            # ---------------------------------
            # 14. Log model to MLflow
            # ---------------------------------

            mlflow.sklearn.log_model(
                sk_model=best_model,
                name="best_category_classifier_5_SVC",
                skops_trusted_types=[
                    "sklearn.tree._tree.Tree",
                    "sklearn.svm._classes.SVC",
                    "scipy.sparse._csr.csr_matrix",
                ],
            )

            print("\nTraining completed successfully!")

            print("Model saved: category_classifier.joblib")
            print("Encoder saved: label_binarizer.joblib")

    except Exception:

        logging.exception("Model training failed")


if __name__ == "__main__":
    category()
