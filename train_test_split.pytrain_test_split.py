import pandas as pd
from sklearn.model_selection import train_test_split

# Student Dataset

data = {
    'Study_Hours': [2,3,4,5,6,7,8,4,5,9],
    'Attendance': [70,75,80,85,90,92,95,82,88,98],
    'Assignments': [60,65,70,75,80,85,90,72,78,95],
    'Marks': [45,55,60,65,75,80,90,62,70,95]
}

df = pd.DataFrame(data)

print("Dataset")
print(df)

# Features
X = df[['Study_Hours', 'Attendance', 'Assignments']]

# Target
y = df['Marks']

# Train Test Split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Features Shape:")
print(X_train.shape)

print("\nTesting Features Shape:")
print(X_test.shape)

print("\nTraining Target Shape:")
print(y_train.shape)

print("\nTesting Target Shape:")
print(y_test.shape)
