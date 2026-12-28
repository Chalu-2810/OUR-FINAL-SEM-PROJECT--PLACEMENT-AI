"""
model_training.py
-----------------
Trains multiple ML models on the placement dataset.
Run: python model_training.py
"""

import pandas as pd
import numpy as np
import joblib
import json
import os
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
)
import warnings
warnings.filterwarnings('ignore')


def load_data(path='dataset/placement_data.csv'):
    df = pd.read_csv(path)
    print(f"[INFO] Dataset: {df.shape[0]} rows × {df.shape[1]} columns")
    print(f"[INFO] Class distribution:\n{df['placement_status'].value_counts()}\n")
    return df


def preprocess(df):
    df = df.copy()

    le = LabelEncoder()
    df['domain_encoded'] = le.fit_transform(df['domain'])

    df['academic_score'] = (
        df['tenth_percentage']  * 0.2 +
        df['twelfth_percentage']* 0.2 +
        df['cgpa'] * 10         * 0.6
    )

    df['skill_score'] = (
        df['aptitude_score']      * 0.30 +
        df['technical_score']     * 0.40 +
        df['communication_score'] * 0.15 +
        df['resume_score']        * 0.15
    )

    df['backlog_penalty'] = df['backlogs'].apply(lambda x: 1 if x == 0 else 0)

    features = [
        'tenth_percentage', 'twelfth_percentage', 'cgpa', 'backlogs',
        'aptitude_score', 'technical_score', 'communication_score',
        'resume_score',
        'domain_encoded', 'academic_score', 'skill_score', 'backlog_penalty'
    ]

    X = df[features]
    y = df['placement_status']

    scaler   = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    os.makedirs('models', exist_ok=True)
    joblib.dump(scaler,   'models/scaler.pkl')
    joblib.dump(le,       'models/label_encoder.pkl')
    joblib.dump(features, 'models/feature_names.pkl')

    print(f"[INFO] Features ({len(features)}): {features}")
    return X_scaled, y


def train_models(X_train, X_test, y_train, y_test):
    models = {
        'Logistic Regression'   : LogisticRegression(max_iter=1000),
        'Decision Tree'         : DecisionTreeClassifier(max_depth=8, random_state=42),
        'Random Forest'         : RandomForestClassifier(n_estimators=150, random_state=42),
        'Gradient Boosting'     : GradientBoostingClassifier(n_estimators=100, random_state=42),
        'SVM'                   : SVC(kernel='rbf', probability=True, random_state=42),
    }

    results = {}
    trained = {}

    print("\n" + "="*60)
    print("MODEL EVALUATION REPORT")
    print("="*60)

    for name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)

        acc  = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred, zero_division=0)
        rec  = recall_score(y_test, y_pred, zero_division=0)
        f1   = f1_score(y_test, y_pred, zero_division=0)
        cv   = cross_val_score(model, X_train, y_train, cv=5, scoring='accuracy').mean()

        results[name] = {
            'accuracy'  : round(acc  * 100, 2),
            'precision' : round(prec * 100, 2),
            'recall'    : round(rec  * 100, 2),
            'f1_score'  : round(f1   * 100, 2),
            'cv_accuracy': round(cv  * 100, 2)
        }
        trained[name] = model

        print(f"\n▶ {name}")
        print(f"  Accuracy  : {acc*100:.2f}%")
        print(f"  Precision : {prec*100:.2f}%")
        print(f"  Recall    : {rec*100:.2f}%")
        print(f"  F1-Score  : {f1*100:.2f}%")
        print(f"  CV Acc(5) : {cv*100:.2f}%")
        print(f"  Confusion :\n{confusion_matrix(y_test, y_pred)}")

    return results, trained


def save_best_model(results, trained):
    best_name  = max(results, key=lambda k: results[k]['f1_score'])
    best_model = trained[best_name]

    joblib.dump(best_model, 'models/trained_model.pkl')
    joblib.dump(trained,    'models/all_models.pkl')

    with open('models/evaluation_results.json', 'w') as f:
        json.dump(results, f, indent=4)

    print("\n" + "="*60)
    print(f"[BEST MODEL] {best_name} (F1: {results[best_name]['f1_score']}%)")
    print("[SAVED] models/trained_model.pkl")
    print("[SAVED] models/all_models.pkl")
    print("[SAVED] models/evaluation_results.json")


if __name__ == '__main__':
    df       = load_data()
    X, y     = preprocess(df)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)
    print(f"\n[SPLIT] Train: {X_train.shape[0]} | Test: {X_test.shape[0]}")
    results, trained = train_models(X_train, X_test, y_train, y_test)
    save_best_model(results, trained)
    print("\n[TRAINING COMPLETE] ✓")
