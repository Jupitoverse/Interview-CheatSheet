# Scikit-learn – Detailed Interview Guide

---

## 1. Core APIs

### 1.1 Data
- `train_test_split(X, y, test_size=0.2, stratify=y)`
- `StandardScaler`, `MinMaxScaler` – fit on train, transform both

**Q: Why fit on train only?**  
A: Avoid data leakage; test simulates unseen data.

### 1.2 Models
| Type | Example |
|------|---------|
| Regression | LinearRegression, Ridge, Lasso |
| Classification | LogisticRegression, RandomForestClassifier, SVC |
| Clustering | KMeans, DBSCAN |
| Dimensionality | PCA |

### 1.3 Workflow
```python
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy_score(y_test, y_pred)
```

### 1.4 Pipeline
```python
pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("clf", RandomForestClassifier())
])
pipe.fit(X_train, y_train)
```

**Q: Pipeline?**  
A: Chain preprocessing + model; one fit/predict; no leakage.

---

## 2. Evaluation

- `accuracy_score`, `precision_score`, `recall_score`, `f1_score`
- `classification_report`, `confusion_matrix`
- `cross_val_score(model, X, y, cv=5)`

**Q: Cross-validation?**  
A: K-fold; fit on K-1, validate on 1; rotate; robust estimate.

---

## 3. Imbalanced Data

- `class_weight="balanced"` in classifiers
- **SMOTE**: Oversample minority
- **Undersample** majority
- Use **F1** or **AUC** instead of accuracy

**Q: Imbalanced?**  
A: class_weight, SMOTE, F1; accuracy misleading.

**Q: SMOTE?**  
A: Synthetic minority oversampling; generate synthetic minority samples.

---

## 4. Hyperparameter Tuning

- `GridSearchCV`, `RandomizedSearchCV`
- Fit on train; best params; refit on full train

**Q: GridSearchCV?**  
A: Exhaustive search over param grid; CV for each; best params.

---

## 5. Interview Q&A (Quick Reference)

| # | Question | Answer |
|---|----------|--------|
| 1 | fit on train only? | Avoid leakage |
| 2 | Pipeline? | Chain preprocessing + model |
| 3 | Imbalanced? | class_weight, SMOTE, F1 |
| 4 | SMOTE? | Synthetic oversampling |
| 5 | GridSearchCV? | Exhaustive param search + CV |
| 6 | train_test_split stratify? | Preserve class distribution |
| 7 | StandardScaler? | Zero mean, unit variance |
| 8 | RandomForest params? | n_estimators, max_depth, min_samples |
| 9 | cross_val_score? | K-fold evaluation |
| 10 | Overfitting? | Cross-val, regularization, more data |
