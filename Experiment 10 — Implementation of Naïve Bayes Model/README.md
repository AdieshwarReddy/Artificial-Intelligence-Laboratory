# Experiment 10: Implementation of Naive Bayes Model

## Aim

To implement the Naive Bayes classification
algorithm using Python and evaluate its
performance using a real-world dataset.

## Objectives

- Understand Bayes' theorem.
- Understand probabilistic classification.
- Implement Gaussian Naive Bayes from scratch.
- Implement Naive Bayes using Scikit-learn.
- Compare both implementations.
- Evaluate classification performance.
- Visualize predictions and confusion matrices.

## Software Requirements

- Python 3.x
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Visual Studio Code or Google Colab

## Theory

Naive Bayes is a supervised machine learning
algorithm based on Bayes' theorem.

It is primarily used for classification tasks.

The algorithm calculates the probability of
each possible class for a given input and
predicts the class with the highest posterior
probability.

It is called "naive" because it assumes that
features are conditionally independent given
the class label.

Although this assumption may not hold in
real-world datasets, Naive Bayes can still
perform effectively in many applications.

## Bayes' Theorem

Bayes' theorem is expressed as:

    P(C|X) = P(X|C) * P(C) / P(X)

Where:

- P(C|X): Posterior probability
- P(X|C): Likelihood
- P(C): Prior probability
- P(X): Evidence

## Prior Probability

The probability of a class before observing
the input features.

    P(C) = Number of samples in class C
           / Total number of samples

## Likelihood

The probability or probability density of
observing the input features given a class.

    P(X|C)

## Posterior Probability

The probability of a class after observing
the input features.

    P(C|X)

## Evidence

The overall probability or probability
density of observing the input.

    P(X)

For classification, the evidence is common
to all candidate classes and can be omitted
when comparing their posterior scores.

## Conditional Independence Assumption

Given a class C, Naive Bayes assumes that
features are conditionally independent.

For input features:

    X = (x1, x2, ..., xn)

The likelihood is represented as:

    P(X|C) = P(x1|C) * P(x2|C)
             * ... * P(xn|C)

The predicted class is:

    C_pred = argmax P(C) * P(X|C)

## Types of Naive Bayes

### 1. Gaussian Naive Bayes

Used primarily for continuous numerical
features.

It models each feature's conditional
distribution using a Gaussian distribution.

Applications:

- Numerical data classification
- Iris flower classification
- Sensor data classification

### 2. Multinomial Naive Bayes

Commonly used with nonnegative feature
counts or frequencies.

Applications:

- Document classification
- Spam detection
- News categorization

### 3. Bernoulli Naive Bayes

Used primarily with binary features.

Applications:

- Word presence or absence
- Binary document features
- Text classification

### 4. Categorical Naive Bayes

Used for discrete categorical features.

Applications:

- Customer classification
- Categorical survey data
- Rule-based categorical datasets

### 5. Complement Naive Bayes

A variation of Multinomial Naive Bayes
that can be useful for imbalanced
text classification datasets.

## Gaussian Naive Bayes

Gaussian Naive Bayes assumes that each
continuous feature follows a Gaussian
distribution within each class.

Gaussian probability density:

    P(x|C) = 1 / sqrt(2 * pi * variance)
             * exp(
                 -(x - mean)^2
                 / (2 * variance)
               )

Where:

- x = Feature value
- mean = Class-specific feature mean
- variance = Class-specific feature variance
- pi = Mathematical constant

## Numerical Stability

Multiplying many small probability values
can cause numerical underflow.

Therefore, this implementation calculates
log probabilities.

    log P(C|X) is proportional to:

    log P(C) + sum(log P(xi|C))

The class with the largest log score
is selected as the predicted class.

## Variance Smoothing

A feature may have zero or extremely
small variance within a class.

This can cause division by zero or
numerical instability.

A small positive value is added to the
estimated variances.

    epsilon = var_smoothing
              * maximum global feature variance

This implementation uses:

    var_smoothing = 1e-9

A positive numerical floor is also used.

## Dataset Description

The Iris dataset is used in this experiment.

It is available directly through Scikit-learn.

The dataset contains measurements of
three species of Iris flowers.

### Dataset Information

| Parameter | Value |
|-----------|-------|
| Dataset | Iris |
| Total samples | 150 |
| Input features | 4 |
| Target classes | 3 |
| Samples per class | 50 |
| Missing values | 0 |
| Task | Multiclass classification |

### Input Features

1. Sepal length in centimeters
2. Sepal width in centimeters
3. Petal length in centimeters
4. Petal width in centimeters

### Target Classes

| Class Label | Species |
|-------------|---------|
| 0 | Iris Setosa |
| 1 | Iris Versicolor |
| 2 | Iris Virginica |

## Sample Dataset

| Sepal Length | Sepal Width | Petal Length | Petal Width | Class |
|--------------|-------------|--------------|-------------|-------|
| 5.1 | 3.5 | 1.4 | 0.2 | Setosa |
| 4.9 | 3.0 | 1.4 | 0.2 | Setosa |
| 7.0 | 3.2 | 4.7 | 1.4 | Versicolor |
| 6.3 | 3.3 | 6.0 | 2.5 | Virginica |

## Data Preprocessing

1. Load the Iris dataset.
2. Separate input features and target labels.
3. Check dataset dimensions.
4. Check for missing values.
5. Split the dataset into training and testing sets.
6. Preserve class proportions using stratification.

Feature scaling is not required for the
standard Gaussian Naive Bayes experiment.

## Training and Testing Split

| Dataset | Percentage | Samples |
|---------|------------|---------|
| Training | 80% | 120 |
| Testing | 20% | 30 |

Random state:

    42

Stratification ensures that each class
has 40 training samples and 10 test samples.

## Algorithm

1. Start.
2. Load the Iris dataset.
3. Separate features and target labels.
4. Split data into training and testing sets.
5. Identify unique target classes.
6. Calculate the prior probability of each class.
7. Calculate class-specific feature means.
8. Calculate class-specific feature variances.
9. Apply variance smoothing.
10. Calculate class log-likelihoods.
11. Add the log prior probabilities.
12. Select the class with the highest score.
13. Predict labels for the test dataset.
14. Calculate classification metrics.
15. Compare with Scikit-learn GaussianNB.
16. Generate output files and visualizations.
17. Stop.

## Pseudocode

    TRAIN(X, y):

        Classes = Unique(y)

        for Class in Classes:

            ClassSamples = Samples belonging to Class

            Prior = Count(ClassSamples) / Count(X)

            Mean = FeatureMean(ClassSamples)

            Variance = FeatureVariance(ClassSamples)

            Store Prior, Mean and Variance

    PREDICT(X):

        for Sample in X:

            for Class in Classes:

                Score = LogPrior(Class)

                for Feature in Sample:

                    Score += GaussianLogLikelihood(
                        Feature,
                        Class
                    )

            Prediction = ClassWithMaximumScore

        return Predictions

## Worked Example of Bayes' Theorem

Suppose an email classifier has two classes:

    Spam
    Not Spam

Assume:

    P(Spam) = 0.4
    P(Not Spam) = 0.6

For an email containing the word "offer":

    P(offer|Spam) = 0.8
    P(offer|Not Spam) = 0.1

Unnormalized posterior scores:

    Spam = 0.8 * 0.4
         = 0.32

    Not Spam = 0.1 * 0.6
             = 0.06

Evidence:

    P(offer) = 0.32 + 0.06
             = 0.38

Normalized posterior probabilities:

    P(Spam|offer) = 0.32 / 0.38
                  = 0.8421

    P(Not Spam|offer) = 0.06 / 0.38
                      = 0.1579

Predicted class:

    Spam

This example illustrates Bayes' theorem.
The actual program uses Gaussian Naive
Bayes for numerical Iris flower features.

## Evaluation Metrics

### Accuracy

The proportion of correctly classified samples.

    Accuracy = Correct Predictions
               / Total Predictions

### Precision

The proportion of predicted positive
samples that are actually positive.

    Precision = TP / (TP + FP)

### Recall

The proportion of actual positive
samples correctly identified.

    Recall = TP / (TP + FN)

### F1-Score

The harmonic mean of precision and recall.

    F1 = 2 * Precision * Recall
         / (Precision + Recall)

### Confusion Matrix

A confusion matrix compares actual
class labels with predicted class labels.

For three classes, the confusion matrix
has dimensions 3 x 3.

Rows represent actual classes.

Columns represent predicted classes.

Diagonal entries represent correct
predictions.

### Macro Average

The arithmetic mean of a metric
calculated separately for each class.

Every class receives equal importance.

### Weighted Average

The average of class-specific metrics
weighted by the number of samples
belonging to each class.

## Complexity Analysis

Let:

- N = Number of training samples
- D = Number of input features
- C = Number of classes
- M = Number of test samples

Training complexity for standard
Gaussian Naive Bayes:

    O(N * D)

The from-scratch implementation also
scans the label array for each class.

Its training complexity is:

    O(N * D + C * N)

Prediction complexity:

    O(M * C * D)

Model parameter storage:

    O(C * D)

These complexities exclude visualization,
CSV generation and evaluation overhead.

## Applications

- Email spam detection
- Sentiment analysis
- Document classification
- News categorization
- Customer classification
- Sensor data classification
- Recommendation systems
- Educational classification tasks

## Advantages

- Simple to understand and implement.
- Fast training and prediction.
- Supports multiclass classification.
- Works well with many high-dimensional datasets.
- Requires relatively little parameter storage.
- Provides probabilistic classification.

## Limitations

- Assumes conditional feature independence.
- GaussianNB assumes Gaussian feature
  distributions within each class.
- Correlated features may affect predictions.
- Estimated probabilities may be poorly calibrated.
- Performance depends on the selected features
  and appropriate likelihood model.

## Generated Output Files

- iris_dataset.csv
- dataset_summary.csv
- feature_distribution.png
- class_distribution.png
- feature_relationships.png
- model_parameters.csv
- model_comparison.csv
- classification_report.txt
- confusion_matrix_scratch.csv
- confusion_matrix_sklearn.csv
- confusion_matrix_scratch.png
- confusion_matrix_sklearn.png
- accuracy_comparison.png
- test_predictions.csv
- sample_prediction.csv

## Result

The Gaussian Naive Bayes classification
algorithm is implemented from scratch
and using Scikit-learn.

Both models are trained and evaluated
using the same Iris dataset split.

Classification performance is evaluated
using accuracy, precision, recall,
F1-score and confusion matrices.

## References

1. Stuart Russell and Peter Norvig,
   Artificial Intelligence: A Modern Approach.

2. Scikit-learn Naive Bayes Documentation:
   https://scikit-learn.org/stable/modules/naive_bayes.html

3. Iris Dataset Documentation:
   https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html
