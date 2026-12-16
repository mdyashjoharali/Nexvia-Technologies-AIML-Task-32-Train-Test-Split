# Train-Test Split

## Internship Details

Organization: Nexvia Technologies

Track: AI & ML Internship Program

Task Number: 32

Task Name: Train-Test Split

---

## Objective

Split a machine learning dataset into training and testing subsets using Scikit-Learn.

---

## Tools Used

- Python
- Pandas
- Scikit-Learn
- Jupyter Notebook

---

## Dataset

Student Performance Dataset

Columns:

- Study_Hours
- Attendance
- Assignments
- Marks

---

## Feature Variables

```python
Study_Hours
Attendance
Assignments
```

---

## Target Variable

```python
Marks
```

---

## Train-Test Split

```python
train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
```

---

## Why Train-Test Split?

Training data is used to train the machine learning model.

Testing data is used to evaluate model performance on unseen data.

---

## Dataset Shapes

Example Output:

```python
X_train Shape = (8,3)
X_test Shape = (2,3)

y_train Shape = (8,)
y_test Shape = (2,)
```

---

## Observations

1. Dataset is divided into training and testing subsets.

2. 80% data is used for training.

3. 20% data is used for testing.

4. Random state ensures reproducibility.

5. Train-test splitting helps evaluate model performance correctly.

---

## Conclusion

Train-Test Split is an important preprocessing step in machine learning. It helps create unbiased model evaluation and prevents overfitting.

---

## Author

MD Yash Johar Ali

GitHub:
https://github.com/mdyashjoharali

Organization:
Nexvia Technologies
