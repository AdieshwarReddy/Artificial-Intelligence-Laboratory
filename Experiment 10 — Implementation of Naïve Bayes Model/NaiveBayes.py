"""
Experiment 10: Implementation of Naive Bayes Model

Features:
- Iris dataset classification
- Gaussian Naive Bayes from scratch
- Scikit-learn GaussianNB
- Log probability calculations
- Variance smoothing
- Model performance comparison
- Confusion matrices
- Sample prediction
- CSV and visualization outputs
"""

from pathlib import Path

import numpy as np
import pandas as pd

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"

RANDOM_STATE = 42
VAR_SMOOTHING = 1e-9


# Gaussian Naive Bayes from scratch

class GaussianNaiveBayesScratch:

    def __init__(self, var_smoothing=1e-9):
        if var_smoothing <= 0:
            raise ValueError(
                "var_smoothing must be positive."
            )

        self.var_smoothing = var_smoothing

        self.classes_ = None
        self.theta_ = None
        self.var_ = None
        self.class_prior_ = None
        self.epsilon_ = None

    def fit(self, X, y):
        X = np.asarray(X, dtype=float)
        y = np.asarray(y)

        if X.ndim != 2:
            raise ValueError("X must be a 2D array.")

        if y.ndim != 1:
            raise ValueError("y must be a 1D array.")

        if len(X) != len(y) or len(X) == 0:
            raise ValueError(
                "Invalid training data dimensions."
            )

        if not np.isfinite(X).all():
            raise ValueError(
                "Training features must be finite."
            )

        self.classes_ = np.unique(y)

        n_samples, n_features = X.shape
        n_classes = len(self.classes_)

        self.theta_ = np.zeros(
            (n_classes, n_features)
        )

        self.var_ = np.zeros(
            (n_classes, n_features)
        )

        self.class_prior_ = np.zeros(n_classes)

        global_variance = np.var(X, axis=0)

        self.epsilon_ = max(
            self.var_smoothing
            * np.max(global_variance),
            np.finfo(float).eps
        )

        for index, class_label in enumerate(
            self.classes_
        ):
            X_class = X[y == class_label]

            self.theta_[index] = np.mean(
                X_class,
                axis=0
            )

            self.var_[index] = (
                np.var(X_class, axis=0)
                + self.epsilon_
            )

            self.class_prior_[index] = (
                len(X_class) / n_samples
            )

        return self

    def joint_log_likelihood(self, X):
        if self.classes_ is None:
            raise ValueError(
                "Train the model before prediction."
            )

        X = np.asarray(X, dtype=float)

        if X.ndim == 1:
            X = X.reshape(1, -1)

        if X.ndim != 2:
            raise ValueError("X must be a 2D array.")

        if X.shape[1] != self.theta_.shape[1]:
            raise ValueError(
                "Incorrect number of input features."
            )

        if not np.isfinite(X).all():
            raise ValueError(
                "Input features must be finite."
            )

        scores = []

        for index in range(len(self.classes_)):
            mean = self.theta_[index]
            variance = self.var_[index]

            log_prior = np.log(
                self.class_prior_[index]
            )

            log_density = (
                -0.5 * np.log(
                    2 * np.pi * variance
                )
                - (
                    (X - mean) ** 2
                    / (2 * variance)
                )
            )

            class_score = (
                log_prior
                + np.sum(log_density, axis=1)
            )

            scores.append(class_score)

        return np.column_stack(scores)

    def predict(self, X):
        scores = self.joint_log_likelihood(X)

        indices = np.argmax(scores, axis=1)

        return self.classes_[indices]

    def predict_proba(self, X):
        scores = self.joint_log_likelihood(X)

        # Stable probability normalization

        shifted_scores = (
            scores
            - np.max(
                scores,
                axis=1,
                keepdims=True
            )
        )

        probabilities = np.exp(shifted_scores)

        probabilities /= np.sum(
            probabilities,
            axis=1,
            keepdims=True
        )

        return probabilities


# Load Iris dataset

def load_dataset():
    iris = load_iris()

    X = iris.data
    y = iris.target

    feature_names = list(iris.feature_names)
    class_names = list(iris.target_names)

    dataframe = pd.DataFrame(
        X,
        columns=feature_names
    )

    dataframe["target"] = y

    dataframe["species"] = [
        class_names[label]
        for label in y
    ]

    dataframe.to_csv(
        OUTPUT_DIR / "iris_dataset.csv",
        index=False
    )

    dataframe[feature_names].describe().to_csv(
        OUTPUT_DIR / "dataset_summary.csv"
    )

    return (
        X,
        y,
        feature_names,
        class_names,
        dataframe
    )


# Display dataset information

def display_dataset_information(
    X,
    y,
    feature_names,
    class_names,
    dataframe
):
    print("\nDATASET INFORMATION")
    print("-" * 55)

    print("Dataset: Iris")
    print("Total Samples:", len(X))
    print("Number of Features:", X.shape[1])
    print("Number of Classes:", len(class_names))

    print(
        "Missing Values:",
        dataframe.isnull().sum().sum()
    )

    print("\nInput Features:")

    for index, feature in enumerate(
        feature_names,
        start=1
    ):
        print(f"{index}. {feature}")

    print("\nClass Distribution:")

    for label, class_name in enumerate(class_names):
        count = np.sum(y == label)

        print(f"{class_name}: {count}")

    print("\nFirst Five Records:")

    print(dataframe.head().to_string(index=False))


# Generate dataset visualizations

def visualize_dataset(dataframe, feature_names):
    sns.set_theme(style="whitegrid")

    # Feature distributions

    figure, axes = plt.subplots(
        2,
        2,
        figsize=(12, 9)
    )

    for ax, feature in zip(
        axes.ravel(),
        feature_names
    ):
        sns.histplot(
            data=dataframe,
            x=feature,
            hue="species",
            element="step",
            common_norm=False,
            ax=ax
        )

        ax.set_title(feature)

    figure.suptitle(
        "Iris Feature Distributions"
    )

    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "feature_distribution.png",
        dpi=200
    )

    plt.close(figure)

    # Class distribution

    plt.figure(figsize=(7, 5))

    sns.countplot(
        data=dataframe,
        x="species"
    )

    plt.title("Iris Class Distribution")
    plt.xlabel("Flower Species")
    plt.ylabel("Number of Samples")

    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "class_distribution.png",
        dpi=200
    )

    plt.close()

    # Feature relationship visualization

    plt.figure(figsize=(8, 6))

    sns.scatterplot(
        data=dataframe,
        x="petal length (cm)",
        y="petal width (cm)",
        hue="species",
        style="species",
        s=70
    )

    plt.title(
        "Petal Length vs Petal Width"
    )

    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "feature_relationships.png",
        dpi=200
    )

    plt.close()


# Display training and testing distribution

def display_split(y_train, y_test, class_names):
    print("\nTRAINING AND TESTING SPLIT")
    print("-" * 55)

    print("Training Samples:", len(y_train))
    print("Testing Samples:", len(y_test))

    print("\nClass-wise Distribution:")

    for label, class_name in enumerate(class_names):
        train_count = np.sum(y_train == label)
        test_count = np.sum(y_test == label)

        print(
            f"{class_name}: "
            f"Train={train_count}, "
            f"Test={test_count}"
        )


# Evaluate classification model

def evaluate_model(
    name,
    y_true,
    y_pred,
    class_names
):
    labels = np.arange(len(class_names))

    accuracy = accuracy_score(
        y_true,
        y_pred
    )

    precision = precision_score(
        y_true,
        y_pred,
        labels=labels,
        average="macro",
        zero_division=0
    )

    recall = recall_score(
        y_true,
        y_pred,
        labels=labels,
        average="macro",
        zero_division=0
    )

    f1 = f1_score(
        y_true,
        y_pred,
        labels=labels,
        average="macro",
        zero_division=0
    )

    matrix = confusion_matrix(
        y_true,
        y_pred,
        labels=labels
    )

    report = classification_report(
        y_true,
        y_pred,
        labels=labels,
        target_names=class_names,
        zero_division=0
    )

    print("\n" + "=" * 60)
    print(name.upper())
    print("=" * 60)

    print(f"Accuracy: {accuracy:.4f}")
    print(f"Accuracy Percentage: {accuracy * 100:.2f}%")
    print(f"Macro Precision: {precision:.4f}")
    print(f"Macro Recall: {recall:.4f}")
    print(f"Macro F1-Score: {f1:.4f}")

    print("\nConfusion Matrix:")
    print(matrix)

    print("\nClassification Report:")
    print(report)

    return {
        "model": name,
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1_score": f1,
        "confusion_matrix": matrix,
        "report": report
    }


# Save and visualize confusion matrix

def save_confusion_matrix(
    matrix,
    class_names,
    model_name,
    filename
):
    dataframe = pd.DataFrame(
        matrix,
        index=class_names,
        columns=class_names
    )

    dataframe.to_csv(
        OUTPUT_DIR / f"{filename}.csv"
    )

    plt.figure(figsize=(7, 6))

    sns.heatmap(
        dataframe,
        annot=True,
        fmt="d",
        cmap="Blues",
        cbar=False
    )

    plt.title(
        f"Confusion Matrix - {model_name}"
    )

    plt.xlabel("Predicted Class")
    plt.ylabel("Actual Class")

    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / f"{filename}.png",
        dpi=200
    )

    plt.close()


# Save model parameters

def save_model_parameters(
    model,
    feature_names,
    class_names
):
    records = []

    for index, class_label in enumerate(
        model.classes_
    ):
        for feature_index, feature in enumerate(
            feature_names
        ):
            records.append({
                "class": class_names[class_label],
                "feature": feature,
                "prior": model.class_prior_[index],
                "mean": model.theta_[
                    index,
                    feature_index
                ],
                "variance": model.var_[
                    index,
                    feature_index
                ]
            })

    pd.DataFrame(records).to_csv(
        OUTPUT_DIR / "model_parameters.csv",
        index=False
    )


# Compare model performance

def compare_models(results):
    records = []

    for result in results:
        records.append({
            "model": result["model"],
            "accuracy": result["accuracy"],
            "precision": result["precision"],
            "recall": result["recall"],
            "f1_score": result["f1_score"]
        })

    comparison = pd.DataFrame(records)

    comparison.to_csv(
        OUTPUT_DIR / "model_comparison.csv",
        index=False
    )

    print("\nMODEL PERFORMANCE COMPARISON")
    print("-" * 70)

    print(
        comparison.to_string(
            index=False,
            float_format=lambda value: (
                f"{value:.4f}"
            )
        )
    )

    # Accuracy comparison chart

    plt.figure(figsize=(8, 5))

    percentages = (
        comparison["accuracy"] * 100
    )

    bars = plt.bar(
        comparison["model"],
        percentages
    )

    for bar, value in zip(bars, percentages):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            value + 1,
            f"{value:.2f}%",
            ha="center"
        )

    plt.ylabel("Accuracy (%)")
    plt.title("Gaussian Naive Bayes Comparison")
    plt.ylim(0, 110)

    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "accuracy_comparison.png",
        dpi=200
    )

    plt.close()


# Save classification reports

def save_reports(results):
    with open(
        OUTPUT_DIR / "classification_report.txt",
        "w",
        encoding="utf-8"
    ) as file:
        for result in results:
            file.write(
                result["model"] + "\n"
            )

            file.write("=" * 60 + "\n")

            file.write(
                f"Accuracy: "
                f"{result['accuracy']:.4f}\n"
            )

            file.write(
                f"Macro Precision: "
                f"{result['precision']:.4f}\n"
            )

            file.write(
                f"Macro Recall: "
                f"{result['recall']:.4f}\n"
            )

            file.write(
                f"Macro F1: "
                f"{result['f1_score']:.4f}\n\n"
            )

            file.write(result["report"])
            file.write("\n\n")


# Save individual test predictions

def save_test_predictions(
    X_test,
    y_test,
    scratch_predictions,
    sklearn_predictions,
    scratch_probabilities,
    feature_names,
    class_names
):
    dataframe = pd.DataFrame(
        X_test,
        columns=feature_names
    )

    dataframe["actual_class"] = [
        class_names[label]
        for label in y_test
    ]

    dataframe["scratch_prediction"] = [
        class_names[label]
        for label in scratch_predictions
    ]

    dataframe["sklearn_prediction"] = [
        class_names[label]
        for label in sklearn_predictions
    ]

    dataframe["scratch_correct"] = (
        y_test == scratch_predictions
    )

    dataframe["sklearn_correct"] = (
        y_test == sklearn_predictions
    )

    for index, class_name in enumerate(class_names):
        dataframe[
            f"probability_{class_name}"
        ] = scratch_probabilities[:, index]

    dataframe.to_csv(
        OUTPUT_DIR / "test_predictions.csv",
        index=False
    )


# Demonstrate prediction for a new flower

def predict_sample(
    scratch_model,
    sklearn_model,
    feature_names,
    class_names
):
    sample = np.array([
        [5.1, 3.5, 1.4, 0.2]
    ])

    scratch_prediction = (
        scratch_model.predict(sample)[0]
    )

    sklearn_prediction = (
        sklearn_model.predict(sample)[0]
    )

    probabilities = (
        scratch_model.predict_proba(sample)[0]
    )

    print("\n" + "=" * 60)
    print("SAMPLE FLOWER CLASSIFICATION")
    print("=" * 60)

    for feature, value in zip(
        feature_names,
        sample[0]
    ):
        print(f"{feature}: {value}")

    print(
        "\nFrom-Scratch Prediction:",
        class_names[scratch_prediction]
    )

    print(
        "Scikit-learn Prediction:",
        class_names[sklearn_prediction]
    )

    print("\nEstimated Class Probabilities:")

    for index, class_name in enumerate(class_names):
        print(
            f"{class_name}: "
            f"{probabilities[index] * 100:.6f}%"
        )

    record = dict(
        zip(feature_names, sample[0])
    )

    record["scratch_prediction"] = (
        class_names[scratch_prediction]
    )

    record["sklearn_prediction"] = (
        class_names[sklearn_prediction]
    )

    for index, class_name in enumerate(class_names):
        record[
            f"probability_{class_name}"
        ] = probabilities[index]

    pd.DataFrame([record]).to_csv(
        OUTPUT_DIR / "sample_prediction.csv",
        index=False
    )


# Verify both implementations

def verify_models(
    scratch_model,
    sklearn_model,
    X_test
):
    scratch_predictions = (
        scratch_model.predict(X_test)
    )

    sklearn_predictions = (
        sklearn_model.predict(X_test)
    )

    scratch_probabilities = (
        scratch_model.predict_proba(X_test)
    )

    sklearn_probabilities = (
        sklearn_model.predict_proba(X_test)
    )

    assert np.isfinite(
        scratch_probabilities
    ).all()

    assert np.all(
        scratch_probabilities >= 0
    )

    assert np.allclose(
        scratch_probabilities.sum(axis=1),
        1.0
    )

    assert np.allclose(
        scratch_model.theta_,
        sklearn_model.theta_
    )

    assert np.allclose(
        scratch_model.var_,
        sklearn_model.var_
    )

    assert np.allclose(
        scratch_model.class_prior_,
        sklearn_model.class_prior_
    )

    assert np.array_equal(
        scratch_predictions,
        sklearn_predictions
    )

    assert np.allclose(
        scratch_probabilities,
        sklearn_probabilities,
        atol=1e-8
    )

    print("\nMODEL VERIFICATION")
    print("-" * 55)

    print("All 8 built-in assertions passed.")

    print(
        "Prediction Agreement:",
        f"{np.mean(scratch_predictions == sklearn_predictions) * 100:.2f}%"
    )

    print(
        "Maximum Probability Difference:",
        np.max(
            np.abs(
                scratch_probabilities
                - sklearn_probabilities
            )
        )
    )


# Main program

def main():
    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    print("=" * 65)
    print("GAUSSIAN NAIVE BAYES CLASSIFICATION")
    print("=" * 65)

    (
        X,
        y,
        feature_names,
        class_names,
        dataframe
    ) = load_dataset()

    display_dataset_information(
        X,
        y,
        feature_names,
        class_names,
        dataframe
    )

    visualize_dataset(
        dataframe,
        feature_names
    )

    (
        X_train,
        X_test,
        y_train,
        y_test
    ) = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=RANDOM_STATE,
        stratify=y
    )

    display_split(
        y_train,
        y_test,
        class_names
    )

    # Train from-scratch model

    scratch_model = GaussianNaiveBayesScratch(
        var_smoothing=VAR_SMOOTHING
    )

    scratch_model.fit(
        X_train,
        y_train
    )

    scratch_predictions = (
        scratch_model.predict(X_test)
    )

    scratch_probabilities = (
        scratch_model.predict_proba(X_test)
    )

    # Train Scikit-learn model

    sklearn_model = GaussianNB(
        var_smoothing=VAR_SMOOTHING
    )

    sklearn_model.fit(
        X_train,
        y_train
    )

    sklearn_predictions = (
        sklearn_model.predict(X_test)
    )

    # Verify model agreement

    verify_models(
        scratch_model,
        sklearn_model,
        X_test
    )

    # Evaluate both models

    scratch_result = evaluate_model(
        "From Scratch",
        y_test,
        scratch_predictions,
        class_names
    )

    sklearn_result = evaluate_model(
        "Scikit-learn",
        y_test,
        sklearn_predictions,
        class_names
    )

    results = [
        scratch_result,
        sklearn_result
    ]

    save_confusion_matrix(
        scratch_result["confusion_matrix"],
        class_names,
        "From Scratch",
        "confusion_matrix_scratch"
    )

    save_confusion_matrix(
        sklearn_result["confusion_matrix"],
        class_names,
        "Scikit-learn",
        "confusion_matrix_sklearn"
    )

    save_model_parameters(
        scratch_model,
        feature_names,
        class_names
    )

    compare_models(results)

    save_reports(results)

    save_test_predictions(
        X_test,
        y_test,
        scratch_predictions,
        sklearn_predictions,
        scratch_probabilities,
        feature_names,
        class_names
    )

    predict_sample(
        scratch_model,
        sklearn_model,
        feature_names,
        class_names
    )

    print("\n" + "=" * 65)
    print("EXPERIMENT COMPLETED")
    print("=" * 65)

    print("Training Samples:", len(X_train))
    print("Testing Samples:", len(X_test))

    print(
        "From-Scratch Accuracy:",
        f"{scratch_result['accuracy'] * 100:.2f}%"
    )

    print(
        "Scikit-learn Accuracy:",
        f"{sklearn_result['accuracy'] * 100:.2f}%"
    )

    print(
        "\nOutput files saved in:",
        OUTPUT_DIR
    )


if __name__ == "__main__":
    main()
