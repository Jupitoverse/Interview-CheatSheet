# Maths for Machine Learning – Interview Guide (50+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| Gradient | Vector of partial derivatives; steepest increase |
| Chain rule | (f∘g)' = f'(g)·g'; backprop |
| PCA | Eigenvectors of covariance; reduce dims |
| Cross-entropy | -Σ p log q; classification loss |
| Bayes | P(A|B) = P(B|A)P(A)/P(B) |
| SVD | A=UΣVᵀ; low-rank approximation |
| L1 vs L2 norm | L1 sparse; L2 smooth |

---

## Top 55 Interview Q&A – Maths for ML

Q1: What is a vector?
> "Ordered list of numbers; 1D array. Row or column. Represents point or direction in space. Dot product measures alignment; norm measures length."

Q2: What is a matrix?
> "2D array of numbers; rows × columns. Represents linear transformation. Matrix-vector product: apply transformation. Matrix multiplication: compose transformations."

Q3: What is the dot product?
> "a·b = Σ aᵢbᵢ. For vectors of same length. Measures similarity when normalized—cosine similarity = dot product of unit vectors. Zero dot product = orthogonal."

Q4: When is dot product used for similarity?
> "When vectors are normalized (unit length), dot product equals cosine similarity. Higher dot product = more similar direction. Used in embeddings, attention, retrieval."

Q5: What is matrix multiplication?
> "(m×n) × (n×p) → (m×p). Element (i,j) = dot product of row i of first with column j of second. Represents composition of linear maps. Order matters—AB ≠ BA in general."

Q6: What is the transpose?
> "Flip rows and columns. (Aᵀ)ᵢⱼ = Aⱼᵢ. (AB)ᵀ = BᵀAᵀ. Used in gradient computation, covariance matrices, attention (QKᵀ)."

Q7: What is the inverse?
> "A⁻¹ such that A⁻¹A = AA⁻¹ = I. Only for square, full-rank matrices. Solve Ax=b via x=A⁻¹b. Numerically use solve(), not explicit inverse."

Q8: What is the determinant?
> "Scalar; measures volume scaling. det(AB)=det(A)det(B). Zero determinant ↔ singular (no inverse). Used in change of variables, probability."

Q9: What is an eigenvalue and eigenvector?
> "Av = λv. v is eigenvector; λ is eigenvalue. Direction unchanged by transform; eigenvalue is scaling factor. Used in PCA, spectral methods, stability analysis."

Q10: What is PCA?
> "Principal Component Analysis. Linear dimensionality reduction. Eigenvectors of covariance matrix (or SVD of centered data). Keep top-k components by variance. Projects onto directions of max variance."

Q11: Why use PCA?
> "Reduce dimensions; remove noise; visualize; speed up learning. Assumes linear structure. For non-linear, use t-SNE, UMAP, or kernel PCA."

Q12: What is SVD?
> "Singular Value Decomposition. A = UΣVᵀ. U, V orthogonal; Σ diagonal (singular values). Low-rank approximation: keep top singular values. Used in PCA, recommendations, matrix completion."

Q13: SVD vs eigenvalue decomposition?
> "Eigenvalue: for square matrices; A = VΛV⁻¹. SVD: for any matrix; A = UΣVᵀ. SVD always exists; more general. For symmetric A, SVD and eigendecomposition related."

Q14: What is a norm?
> "Measures vector size. L1: Σ|xᵢ|. L2: √(Σxᵢ²) Euclidean. L∞: max|xᵢ|. Norm = 0 iff vector = 0; triangle inequality. Used in regularization, distance, gradient clipping."

Q15: L1 vs L2 norm?
> "L1: sparse; promotes zeros (Lasso). L2: smooth; penalizes large values (Ridge). L1 is not differentiable at 0; L2 is. Geometric: L1 = diamond; L2 = circle."

Q16: What is the gradient?
> "Vector of partial derivatives. ∇f = (∂f/∂x₁, ..., ∂f/∂xₙ). Points in direction of steepest increase. Magnitude = rate of increase. For minimization, move opposite to gradient."

Q17: Why negative gradient for minimization?
> "Gradient points uphill. To minimize, we move downhill—opposite direction. θ = θ - η∇L. η is learning rate (step size)."

Q18: What is a partial derivative?
> "Derivative with respect to one variable, others held constant. ∂f/∂xᵢ. Used when f depends on multiple variables. Gradient collects all partials."

Q19: What is the chain rule?
> "(f∘g)'(x) = f'(g(x))·g'(x). For multivariable: ∂L/∂w = ∂L/∂a · ∂a/∂z · ∂z/∂w. Foundation of backpropagation—multiply local derivatives through the computation graph."

Q20: How does chain rule apply to backprop?
> "Loss L depends on output, output on previous layer, etc. Chain rule: ∂L/∂w = product of derivatives along path. Backprop computes efficiently—one backward pass. Each layer multiplies upstream gradient by local derivative."

Q21: What is the Jacobian?
> "Matrix of partial derivatives. Jᵢⱼ = ∂yᵢ/∂xⱼ. For vector-to-vector function. Gradient is Jacobian of scalar-to-vector (row or column). Used in backprop through vector operations."

Q22: What is the Hessian?
> "Matrix of second partial derivatives. Hᵢⱼ = ∂²f/∂xᵢ∂xⱼ. Symmetric for smooth f. Used in second-order optimization (Newton), curvature, saddle points. Expensive to compute and store."

Q23: What is convexity?
> "Function f is convex if line segment between any two points lies above graph. f(λx+(1-λ)y) ≤ λf(x)+(1-λ)f(y). Convex optimization: unique global minimum; gradient descent finds it."

Q24: What is a saddle point?
> "Critical point (gradient=0) that's neither min nor max. In some directions it's minimum; others, maximum. Problem in high-dim non-convex optimization. Second-order info or momentum can help escape."

Q25: What is the mean?
> "Average: μ = (1/n)Σxᵢ. Expected value for sample. Measure of central tendency. Sensitive to outliers."

Q26: What is variance?
> "E[(X-μ)²]. Spread around mean. σ². In squared units. Sample variance: divide by n-1 (unbiased estimator)."

Q27: What is standard deviation?
> "√(variance). Same units as data. σ. More interpretable than variance. 68% of normal distribution within 1 std of mean."

Q28: Variance vs standard deviation?
> "Variance = σ²; std = σ. Variance in squared units; std in original units. Std used for interpretation; variance for math (additivity of independent vars)."

Q29: What is covariance?
> "Cov(X,Y) = E[(X-μₓ)(Y-μᵧ)]. Measures linear association. Positive: X and Y tend to move together. Zero: uncorrelated (not necessarily independent)."

Q30: What is correlation?
> "Covariance normalized by stds. ρ = Cov(X,Y)/(σₓσᵧ). Range [-1, 1]. 1: perfect positive; -1: perfect negative; 0: no linear correlation. Invariant to scale."

Q31: Correlation vs causation?
> "Correlation: linear association. Causation: one causes the other. Correlation ≠ causation—third variable, reverse causality. Establish causation via experiments, causal inference."

Q32: What is the normal distribution?
> "Bell curve. Mean μ, std σ. 68-95-99.7 rule. Many sums/means are approximately normal (CLT). Maximum entropy for given mean and variance."

Q33: Why assume normal in ML?
> "CLT: sums/means tend to normal. Convenient math (MLE, Bayesian). Often good enough. Robustness: many methods work with approximate normality."

Q34: What is the Central Limit Theorem?
> "Sum of i.i.d. random variables (with finite variance) tends to normal as n→∞. Sample mean ≈ normal for large n. Foundation for inference and confidence intervals."

Q35: What is Bayes' theorem?
> "P(A|B) = P(B|A)P(A) / P(B). Prior P(A), likelihood P(B|A), posterior P(A|B). Update belief with evidence. Core of Bayesian inference."

Q36: Bayes in ML?
> "Naive Bayes classifier. Bayesian networks. Posterior over parameters (Bayesian neural nets). Prior = regularization. Posterior predictive for uncertainty."

Q37: What is maximum likelihood?
> "Choose parameters θ to maximize P(data|θ). Equivalent to minimizing negative log-likelihood. Frequentist approach. MLE is consistent and asymptotically normal under conditions."

Q38: What is entropy?
> "H(X) = -Σ p(x) log p(x). Measure of uncertainty. Maximum for uniform; zero for deterministic. In bits (log₂) or nats (ln)."

Q39: What is cross-entropy?
> "H(p,q) = -Σ p(x) log q(x). When true dist p, predicted q. Minimizing cross-entropy = matching q to p. Classification loss: one-hot p, softmax q."

Q40: What is KL divergence?
> "D(p||q) = Σ p log(p/q). Measures difference between distributions. Not symmetric. Zero iff p=q. Cross-entropy - entropy = KL."

Q41: KL divergence in ML?
> "Used in VAEs (regularizer), policy gradient, model comparison. Minimize KL to match distributions. Watch for numerical stability (log of zero)."

Q42: What is mutual information?
> "I(X;Y) = H(X) - H(X|Y). Reduction in uncertainty of X given Y. Measures dependence. Zero iff independent. Used in feature selection, representation learning."

Q43: What is information gain?
> "Reduction in entropy after split. Used in decision trees. Choose split that maximizes information gain (or gain ratio)."

Q44: What is the softmax function?
> "softmax(xᵢ) = exp(xᵢ) / Σ exp(xⱼ). Converts logits to probability distribution. Sum to 1. Gradient: ∂ softmaxᵢ/∂xⱼ involves softmaxᵢ(δᵢⱼ - softmaxⱼ)."

Q45: What is the sigmoid function?
> "σ(x) = 1/(1+e^(-x)). Maps to (0,1). Used for binary probability. Derivative: σ'(x) = σ(x)(1-σ(x)). Saturates at extremes."

Q46: What is log-sum-exp?
> "LSE(x) = log(Σ exp(xᵢ)). Numerically stable way to compute log of sum of exps. Used in softmax, log-likelihood. LSE - xᵢ = log softmax."

Q47: What is numerical stability?
> "Avoid overflow (exp(large)), underflow (exp(small)), catastrophic cancellation. Tricks: log-sum-exp, subtract max before softmax, use log-space for products."

Q48: What is the bias-variance decomposition?
> "MSE = Bias² + Variance + Noise. Bias: error from wrong assumptions. Variance: error from sensitivity to training set. Trade-off: complex model = low bias, high variance."

Q49: What is regularization in optimization?
> "Add penalty to loss. L1: sparsity. L2: shrink weights. Constrains solution; prevents overfitting. Equivalent to prior in Bayesian view."

Q50: What is convex optimization?
> "Minimize convex function over convex set. Nice properties: local min = global min; gradient descent converges. LP, QP, many ML losses (with right model) are convex."

Q51: What is Lagrange multiplier?
> "Optimize f(x) subject to g(x)=0. Solve ∇f = λ∇g. λ is Lagrange multiplier. Used in constrained optimization. KKT conditions generalize to inequalities."

Q52: What is the Cauchy-Schwarz inequality?
> "|a·b| ≤ ||a|| ||b||. Equality iff a, b parallel. Used in proofs. Implies cosine similarity in [-1,1]."

Q53: What is Jensen's inequality?
> "For convex f: f(E[X]) ≤ E[f(X)]. For concave f, inequality flips. Used in ELBO (VAE), EM, proofs. Log is concave: E[log X] ≤ log E[X]."

Q54: What is Monte Carlo estimation?
> "Estimate expectation by sample average. E[f(X)] ≈ (1/n)Σ f(xᵢ). Used when integral is intractable. Variance reduces as 1/√n."

Q55: What math is most important for ML?
> "Linear algebra (vectors, matrices, decomposition), calculus (gradients, chain rule), probability (distributions, Bayes, MLE), optimization (gradient descent, convexity). Information theory for some areas."

---

## Key Talking Points

- Gradient: steepest increase; negative for minimization.
- Chain rule: backprop foundation.
- PCA/SVD: dimensionality reduction, low-rank approximation.
- Probability: Bayes, MLE, cross-entropy, KL.
- Norms: L1 sparse, L2 smooth.
- Convexity: local = global; nice optimization.
