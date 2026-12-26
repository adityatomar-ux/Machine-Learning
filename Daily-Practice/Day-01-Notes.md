# Day 01 – Placement Prediction using Logistic Regression

## 1. Objective
To predict whether a student gets placed based on CGPA and IQ using Logistic Regression.

## 2. Libraries Used
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- MLxtend
- Pickle

## 3. Concepts Learned

### Data Handling
- `pd.read_csv()` – Read CSV dataset.
- `df.head()` – Display first five rows.
- `df.info()` – Get dataset information.

### Data Visualization
- `plt.scatter()` – Create a scatter plot.
- `c=df['placement']` – Give points colors based on placement values.

### Feature Selection
- X – Independent variables (CGPA and IQ).
- y – Dependent variable (Placement).

### Train-Test Split
- `train_test_split()` – Divide data into training and testing sets.

### Feature Scaling
- `StandardScaler()` – Standardize numerical features.
- `fit_transform()` – Learn scaling values and transform training data.
- `transform()` – Apply the same scaling to testing data.

### Model Training
- `LogisticRegression()` – Create classification model.
- `fit()` – Train the model.
- `predict()` – Predict placement.

### Model Evaluation
- `accuracy_score()` – Calculate prediction accuracy.

### Visualization
- `plot_decision_regions()` – Visualize the model's decision boundary.

### Model Saving
- `pickle.dump()` – Save a trained model.

## 4. ML Workflow

Dataset → Train-Test Split → Standard Scaling → Logistic Regression → Prediction → Accuracy Evaluation

## 5. What I Learned

I learned how Logistic Regression performs binary classification using CGPA and IQ.

I also learned why feature scaling is required, how to split a dataset, how to evaluate a model and how to visualize its decision boundary.

## 6. Results

Actual accuracy: Add your result after running the code.

## 7. Future Learning
- Decision Tree Classifier
- Random Forest Classifier
- Cross Validation
- Hyperparameter Tuning