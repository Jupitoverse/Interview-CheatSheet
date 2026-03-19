# Machine Learning – Interview Guide (50+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| Supervised vs Unsupervised | Labeled (X,y) vs unlabeled; classification/regression vs clustering |
| Bias vs Variance | Underfitting vs overfitting |
| L1 vs L2 | Sparse (feature selection) vs shrink weights |
| Precision vs Recall | TP/(TP+FP) vs TP/(TP+FN) |
| Bagging vs Boosting | Parallel, reduce variance vs sequential, reduce bias |
| XGBoost | Gradient boosting; trees; regularization |
| Cross-validation | K-fold; robust generalization estimate |
| Feature scaling | Standardization/min-max; needed for distance-based and GD |

---

## Top 55 Interview Q&A – Machine Learning

Q1: What is supervised vs unsupervised learning?
> "Supervised learning uses labeled data (X, y)—we predict y from X. Examples: classification, regression. Unsupervised has no labels—we find structure: clustering, dimensionality reduction, anomaly detection. Semi-supervised uses some labels; reinforcement uses rewards. Self-supervised derives labels from the data itself, like BERT's masked language modeling."

Q2: What is the bias–variance trade-off?
> "Bias is error from wrong assumptions—underfitting, model too simple. Variance is error from sensitivity to the training set—overfitting, model too complex. Total error ≈ Bias² + Variance + Irreducible noise. We balance: increase model complexity to reduce bias, but that increases variance. Regularization, more data, and cross-validation help find the sweet spot."

Q3: How do you reduce overfitting?
> "Use more training data. Add regularization (L1/L2, dropout). Use simpler models or fewer parameters. Early stopping: stop training when validation loss starts rising. Data augmentation. Ensemble methods like bagging. In deep learning: dropout, batch norm, weight decay."

Q4: How do you reduce underfitting?
> "Add more features or use feature engineering. Increase model capacity (more layers, more neurons). Reduce regularization. Train longer. Check if the model class can represent the target—e.g. linear model can't learn XOR; need non-linearity."

Q5: What is L1 (Lasso) vs L2 (Ridge) regularization?
> "L1 adds |w| to the loss; drives some weights to exactly zero—sparse solution, feature selection. L2 adds w²; shrinks all weights toward zero—smooth, stable. Elastic Net combines both. L1 is good when you expect few relevant features; L2 when all features might help a bit."

Q6: What is cross-validation and why use it?
> "Cross-validation splits data into K folds; train on K-1, validate on 1; rotate so each fold is validation once. Average the scores. Gives a more robust estimate of generalization than a single train/val split. Use stratified K-fold for classification to preserve class distribution. Leave-one-out when data is very small."

Q7: What is stratified K-fold?
> "Ensures each fold has approximately the same proportion of each class as the full dataset. Critical for imbalanced data—random split might put all minority class in one fold. Use StratifiedKFold in scikit-learn for classification."

Q8: What is precision and when do you optimize for it?
> "Precision = TP / (TP + FP)—of all predicted positives, how many are correct? Optimize when false positives are costly: spam filter blocking real mail, fraud alerts bothering customers. High precision means fewer false alarms."

Q9: What is recall and when do you optimize for it?
> "Recall = TP / (TP + FN)—of all actual positives, how many did we find? Optimize when missing a positive is costly: disease screening, defect detection. High recall means we don't miss many real cases."

Q10: What is F1 score?
> "F1 = 2 × (Precision × Recall) / (Precision + Recall)—harmonic mean. Balances precision and recall. Use when you need a single metric and both matter. F1 is harsh on imbalance—if one is low, F1 is low."

Q11: When precision over recall?
> "When false positives are expensive or annoying: spam filter (don't block real mail), recommendation (don't suggest bad items). Precision-focused: we'd rather miss some positives than wrongly flag negatives."

Q12: When recall over precision?
> "When false negatives are dangerous: cancer screening (don't miss a case), security (don't miss a threat). Recall-focused: we'd rather have false alarms than miss real positives."

Q13: What is AUC-ROC?
> "Area Under the ROC curve. ROC plots TPR vs FPR at various thresholds. AUC = probability that a random positive ranks above a random negative. Threshold-independent—good for comparing models. AUC = 0.5 is random; 1.0 is perfect. Use when you care about ranking, not a fixed threshold."

Q14: What is AUC-PR and when to use it?
> "Area under the Precision-Recall curve. More informative than ROC when classes are imbalanced—ROC can look good even with many false positives if negatives dominate. AUC-PR focuses on the positive class. Use for imbalanced datasets."

Q15: What is the confusion matrix?
> "2×2 table: TP, FP, TN, FN. Rows are actual; columns are predicted. From it we derive precision, recall, specificity, F1. Essential for understanding model behavior beyond accuracy—especially when classes are imbalanced."

Q16: What is bagging and how does it reduce variance?
> "Bootstrap Aggregating: sample with replacement to create multiple training sets; train a model on each; average predictions (regression) or majority vote (classification). Reduces variance because averaging smooths out individual model errors. Trees are ideal—high variance, low bias. Random Forest is bagging plus random feature subsets."

Q17: What is boosting and how does it work?
> "Sequential: each model corrects the errors of the previous ones. Examples: AdaBoost (reweights misclassified samples), gradient boosting (fits residuals). Reduces bias. Models are typically weak learners (e.g. shallow trees). XGBoost, LightGBM, CatBoost are modern implementations."

Q18: Bagging vs Boosting—key differences?
> "Bagging: parallel, independent models; reduces variance; good for high-variance, low-bias models. Boosting: sequential; each corrects previous; reduces bias; can overfit if too many iterations. Bagging is more robust to overfitting; boosting often achieves higher accuracy but needs tuning."

Q19: What is XGBoost and why is it popular?
> "Extreme Gradient Boosting—efficient gradient boosting with regularization. Features: L1/L2 regularization, handles missing values, built-in cross-validation, parallelization, early stopping. Often wins Kaggle. Use for tabular data when you need strong performance and can tune hyperparameters."

Q20: What is gradient descent?
> "Iterative optimization: update parameters in the direction that decreases the loss. θ = θ - η ∇L. Learning rate η controls step size. Batch GD uses all data per step; SGD uses one sample; mini-batch uses a small batch. Converges to a local minimum (or saddle) for convex problems."

Q21: What is the learning rate and how do you choose it?
> "Step size for parameter updates. Too high: overshoot, instability, divergence. Too low: slow convergence. Common: start with 0.01 or 0.001; use a scheduler (reduce on plateau, cosine). Grid search or learning rate finder. Adam and other adaptives often reduce the need for manual tuning."

Q22: What is Adam optimizer?
> "Adaptive learning rate: combines momentum (smooth updates) and RMSProp (per-parameter scaling). Often the default for neural networks. Converges fast; less sensitive to learning rate. β1, β2 control momentum and scaling decay. Good default: β1=0.9, β2=0.999."

Q23: Why is feature scaling important?
> "Puts features on comparable scales. Critical for distance-based algorithms (KNN, SVM, K-means)—otherwise large-scale features dominate. Gradient descent converges faster with scaled features. Tree-based models (RF, XGBoost) don't need it—splits are on thresholds. Use StandardScaler (zero mean, unit variance) or MinMaxScaler (0–1) as default."

Q24: Standardization vs Min-Max normalization?
> "Standardization: (x - mean) / std → mean 0, std 1. Preserves outliers; works well for many algorithms. Min-Max: (x - min) / (max - min) → [0, 1]. Sensitive to outliers; use when you know bounds. For neural networks, standardization is common."

Q25: Do tree-based models need feature scaling?
> "No. Trees split on feature thresholds; scaling doesn't change the relative order of values, so the same splits are chosen. Only affects algorithms that use distances or gradients."

Q26: What is overfitting and how do you detect it?
> "Model fits training data too well but fails to generalize. Signs: train accuracy much higher than validation; validation loss rises while train loss falls. Detect via train/val split and learning curves. Fix with more data, regularization, simpler model, early stopping."

Q27: What is the train/validation/test split?
> "Train: fit the model. Validation: tune hyperparameters, choose model. Test: final evaluation, never used for decisions. Typical 70/15/15 or 80/10/10. With cross-validation, you have train+val for tuning; hold out test for final estimate."

Q28: What is cross-validation for hyperparameter tuning?
> "For each hyperparameter setting, run K-fold CV; average validation score. Pick the setting with best average. Prevents overfitting to a single validation set. Use GridSearchCV or RandomizedSearchCV in scikit-learn."

Q29: What is bias in a model (statistical sense)?
> "Expected difference between prediction and true value. High bias = systematic error, underfitting. Low bias model can capture complex patterns but may have high variance. We balance bias and variance."

Q30: What is regularization and why does it help?
> "Adds a penalty term to the loss to constrain model complexity. L1/L2 on weights, dropout, early stopping. Prevents weights from growing too large; reduces overfitting. Regularization effectively reduces model capacity or encourages simpler solutions."

Q31: What is dropout?
> "Randomly zero out a fraction of neurons during training. Prevents co-adaptation; acts as ensemble of sub-networks. At test time, scale by (1 - dropout_rate) or use all units. Common: 0.2–0.5. Effective regularizer for neural networks."

Q32: What is early stopping?
> "Stop training when validation loss stops improving (or starts rising). Prevents overfitting without explicit regularization. Store best model weights; restore them at the end. Patience: how many epochs to wait before stopping. Simple and effective."

Q33: What is the curse of dimensionality?
> "As dimensions increase, data becomes sparse; distance metrics become less meaningful; you need exponentially more samples. Affects KNN, clustering, and any distance-based method. Mitigations: feature selection, dimensionality reduction (PCA), more data."

Q34: What is PCA?
> "Principal Component Analysis: linear dimensionality reduction. Finds orthogonal directions of maximum variance. Projects data onto top K components. Use for visualization, noise reduction, or before other models. Assumes linear structure; for non-linear, use t-SNE, UMAP."

Q35: What is t-SNE and when to use it?
> "t-Distributed Stochastic Neighbor Embedding: non-linear dimensionality reduction, usually to 2D for visualization. Preserves local structure; clusters appear as tight groups. Not for feature reduction for modeling—distances and global structure are distorted. Use for exploratory visualization."

Q36: What is K-means and how does it work?
> "Partitions data into K clusters. Iterate: assign each point to nearest centroid; recompute centroids as mean of assigned points. Minimizes within-cluster variance. Sensitive to initialization—use k-means++. Need to choose K (elbow method, silhouette). Assumes spherical clusters."

Q37: What is the elbow method?
> "Plot inertia (within-cluster sum of squares) vs K. Look for an 'elbow' where the curve bends—diminishing returns. Subjective; sometimes no clear elbow. Alternative: silhouette score, or domain knowledge."

Q38: What is classification vs regression?
> "Classification predicts discrete labels (binary or multi-class). Regression predicts continuous values. Different loss functions: cross-entropy for classification, MSE/MAE for regression. Some algorithms do both (e.g. trees, neural nets) with different output layers."

Q39: What is logistic regression?
> "Despite the name, it's classification. Models P(y=1|x) via sigmoid of linear combination. Uses cross-entropy loss. Outputs probabilities. Interpretable: coefficients show feature importance. Linear decision boundary; use polynomial features for non-linearity."

Q40: What is the sigmoid function?
> "σ(x) = 1 / (1 + e^(-x)). Maps any value to (0, 1). Used as activation in logistic regression for probability output. Gradient: σ'(x) = σ(x)(1 - σ(x)). Saturates at extremes—can cause vanishing gradients in deep nets."

Q41: What is the difference between MSE and MAE?
> "MSE = mean squared error; penalizes large errors more (quadratic). MAE = mean absolute error; linear penalty. MSE is differentiable everywhere; MAE has zero gradient at zero. Use MSE when large errors are much worse; MAE when you want equal weight to all errors. MSE is common for regression."

Q42: What is R² (R-squared)?
> "Proportion of variance in y explained by the model. R² = 1 - (SS_res / SS_tot). Ranges from -∞ to 1; 1 is perfect fit, 0 means model is as good as predicting mean. Can be negative if model is worse than mean. Adjusted R² penalizes extra predictors."

Q43: What is feature engineering?
> "Creating new features from raw data to improve model performance. Examples: binning, polynomial features, interaction terms, aggregations, date parts. Domain knowledge is key. Often more impactful than model choice. Can include encoding (one-hot, target encoding)."

Q44: What is one-hot encoding?
> "Convert categorical variable to binary columns—one per category. Value 1 in the column for that category, 0 elsewhere. Prevents ordinal assumption (e.g. 'small' < 'medium' < ' large'). Can cause high dimensionality for many categories—consider embedding or target encoding."

Q45: What is target encoding?
> "Replace category with mean of target for that category. Captures predictive power. Risk: overfitting—use leave-one-out or smoothing. Good for high-cardinality categoricals. Can leak target; use only on training data when computing stats."

Q46: What is imbalanced data and how do you handle it?
> "One class much more frequent than another. Accuracy is misleading. Approaches: use precision/recall/F1, AUC-PR; oversample minority (SMOTE) or undersample majority; class weights; anomaly detection framing; collect more minority data. Choose metric and strategy based on business cost."

Q47: What is SMOTE?
> "Synthetic Minority Over-sampling: creates synthetic minority samples by interpolating between existing ones. Reduces overfitting vs simple duplication. Use with care—can create unrealistic samples. Often combined with undersampling of majority."

Q48: What is cross-entropy loss?
> "For classification: -Σ y log(ŷ). Measures difference between true distribution and predicted. For binary: BCE. For multi-class: categorical cross-entropy. Penalizes confident wrong predictions heavily. Standard for classification with softmax/sigmoid output."

Q49: What is a learning curve?
> "Plot train and validation metric vs training set size (or epochs). If both plateau with a gap: overfitting. If both low: underfitting. If validation still improving with more data: collect more data. Guides next steps for model improvement."

Q50: What is hyperparameter tuning?
> "Choosing parameters not learned by training: learning rate, regularization, tree depth, etc. Methods: grid search (exhaustive), random search (sample), Bayesian optimization (model-based). Use cross-validation to evaluate. Separate validation set for final model selection."

Q51: What is a baseline model?
> "Simple model to establish minimum performance: mean prediction, random, or a trivial model (e.g. logistic regression). Your complex model should beat the baseline. Baselines set expectations and validate the problem is learnable."

Q52: What is transfer learning?
> "Use a model pre-trained on one task for another. Fine-tune last layers or entire model on your data. Saves data and compute. Common in vision (ImageNet) and NLP (BERT). Works when source and target are related."

Q53: What is ensemble learning?
> "Combine multiple models for better performance. Bagging (voting/averaging), boosting (sequential correction), stacking (meta-learner on top). Reduces variance (bagging) or bias (boosting). Often wins competitions; used in production (Random Forest, XGBoost)."

Q54: What is the difference between parametric and non-parametric models?
> "Parametric: fixed number of parameters (e.g. linear regression). Non-parametric: parameters grow with data (e.g. KNN, decision trees). Parametric: faster, less data; non-parametric: flexible, can overfit with small data."

Q55: How do you handle missing values?
> "Delete: if few missing, remove rows/columns. Impute: mean/median/mode for numeric; mode for categorical. Model-based: KNN imputation, iterative imputation (MICE). For trees: some algorithms (XGBoost) handle missing natively. Consider if missing is informative (e.g. 'not provided' vs 'zero')."

---

## Key Talking Points

- Bias–variance trade-off; overfitting vs underfitting.
- Metrics: precision, recall, F1, AUC-ROC; choose by business cost.
- Regularization: L1/L2, dropout, early stopping.
- Bagging reduces variance; boosting reduces bias. XGBoost for tabular.
- Cross-validation for robust evaluation; stratified for imbalanced.
- Feature scaling for distance-based and gradient descent; trees don't need it.
