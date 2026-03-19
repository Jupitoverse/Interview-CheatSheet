# Deep Learning – Interview Guide (50+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| Perceptron | Single neuron; linear classifier |
| ReLU | max(0,x); avoids vanishing gradient |
| Backpropagation | Chain rule; gradients from output to input |
| Dropout | Randomly zero neurons; prevents overfitting |
| Batch norm | Normalize layer inputs; stabilizes training |
| CNN | Convolution + pooling; local patterns, translation invariance |
| LSTM | Gates + cell state; addresses vanishing gradient |
| Adam | Adaptive lr; momentum + RMSProp |

---

## Top 55 Interview Q&A – Deep Learning

Q1: What is a perceptron?
> "A single artificial neuron: inputs × weights + bias, passed through an activation (often step function for classification). Linear classifier—can only learn linearly separable patterns. Multi-layer perceptron (MLP) stacks multiple layers for non-linear decision boundaries."

Q2: Why do we need non-linear activation?
> "Without non-linearity, stacking linear layers is equivalent to one linear layer: W3(W2(W1x)) = Wx. Non-linearity lets the network approximate arbitrary functions. ReLU, sigmoid, tanh introduce non-linearity. Essential for learning complex patterns."

Q3: What is the universal approximation theorem?
> "A feedforward network with one hidden layer and sufficient width can approximate any continuous function (on compact domains) to arbitrary precision. In practice, deeper networks are often more efficient—fewer parameters for same expressiveness."

Q4: ReLU vs Sigmoid—why ReLU in hidden layers?
> "ReLU avoids vanishing gradients—gradient is 0 or 1, doesn't saturate for positive x. Sigmoid saturates at extremes; gradient → 0. ReLU is faster (no exp), induces sparsity (dead neurons for negative input). Sigmoid used at output for probability (binary)."

Q5: What is the dying ReLU problem?
> "Neurons with negative inputs always output 0; gradient is 0, so they never update—'dead'. Leaky ReLU: max(αx, x) for small α keeps small gradient. PReLU: learn α. ELU also addresses this. Common in deep networks with high learning rates."

Q6: What is softmax and when do you use it?
> "Softmax(x_i) = exp(x_i) / Σ exp(x_j). Converts logits to probability distribution (sum to 1). Use at output for multi-class classification. Combined with cross-entropy loss. Numerically stable: subtract max before exp."

Q7: What is backpropagation?
> "Algorithm to compute gradients of the loss w.r.t. each weight using the chain rule. Propagates error from output backward through layers. Each layer receives gradient from above, computes local gradient, passes to layer below. Enables gradient-based optimization."

Q8: Why the chain rule?
> "Loss is a composition of layers: L(f_N(...f_1(x))). Chain rule: ∂L/∂w = ∂L/∂a_N × ∂a_N/∂a_{N-1} × ... × ∂a_1/∂w. Each term is local to a layer. Backprop computes these efficiently in one forward and one backward pass."

Q9: What is vanishing gradient?
> "In deep networks, gradients can become very small as they propagate backward. Occurs when activations saturate (sigmoid, tanh) or when many small values multiply. ReLU, residual connections, and careful initialization help. LSTM addresses it in RNNs."

Q10: What is exploding gradient?
> "Gradients grow exponentially backward. Causes NaN, instability. Fix: gradient clipping (cap norm), lower learning rate, better initialization. Common in RNNs with long sequences."

Q11: What is gradient clipping?
> "Limit gradient magnitude: clip by value (cap each component) or by norm (scale if ||g|| > max_norm). Prevents exploding gradients. Essential for RNNs and Transformers. Typical max_norm: 1.0."

Q12: What is dropout and how does it work?
> "Randomly set a fraction p of neurons to 0 during training. Prevents co-adaptation—neurons can't rely on specific others. At test time: use all neurons, scale activations by (1-p) or use inverted dropout in training. Common p: 0.2–0.5."

Q13: What is batch normalization?
> "Normalize activations across the batch: subtract mean, divide by std. Add learned scale and shift (γ, β). Stabilizes training; allows higher learning rates; acts as regularizer. Usually after linear, before activation. Use carefully with batch size—small batches can hurt."

Q14: Batch norm vs Layer norm?
> "Batch norm: normalize across batch and spatial dimensions. Layer norm: normalize across features for each sample. Layer norm doesn't depend on batch size; used in Transformers. Batch norm common in CNNs. Layer norm for variable batch/sequence lengths."

Q15: What is weight initialization and why does it matter?
> "Initial weights affect training dynamics. Too large: exploding activations. Too small: vanishing. Xavier/Glorot: scale by 1/√n_in. He/Kaiming: scale by √(2/n_in) for ReLU. Critical for deep networks—bad init can prevent learning."

Q16: What is the learning rate and how do you tune it?
> "Step size for gradient updates. Too high: divergence. Too low: slow convergence. Start with 1e-3 or 1e-2; use scheduler (reduce on plateau, cosine decay). Learning rate finder: increase lr, plot loss—choose before it spikes. Adam is less sensitive than SGD."

Q17: SGD vs Adam—when to use which?
> "SGD: simpler; can generalize better for some tasks (especially with momentum). Adam: adaptive per-parameter lr; converges faster; often default. AdamW improves Adam with proper weight decay. For CNNs, SGD+momentum sometimes wins; for Transformers, Adam/AdamW is standard."

Q18: What is momentum?
> "Accumulate past gradients: v = μv + g; θ = θ - lr × v. Dampens oscillations; accelerates in consistent directions. μ typically 0.9. Nesterov momentum: look-ahead gradient. Helps SGD escape saddle points."

Q19: What is Adam and how does it work?
> "Combines momentum and RMSProp. Maintains first moment (mean of gradients) and second moment (variance). Bias correction for warmup. Adaptive lr per parameter. Default: β1=0.9, β2=0.999. Often the best default optimizer."

Q20: What is learning rate warmup?
> "Start with small lr; increase over first N steps or epochs. Stabilizes early training when gradients are noisy. Common in Transformers. Linear or cosine warmup. Then decay or constant."

Q21: What is early stopping?
> "Stop training when validation loss stops improving. Prevents overfitting. Store best weights; restore at end. Patience: how many epochs to wait. Simple and effective regularizer."

Q22: What is data augmentation?
> "Apply random transformations to training data: crop, flip, rotate, color jitter, mixup, cutout. Increases effective data; improves generalization. Domain-specific—images: geometric/color; text: back-translation, synonym replacement."

Q23: What is a convolution and why use it for images?
> "Filter slides over input; dot product at each position. Detects local patterns (edges, textures). Parameter sharing: same filter everywhere—translation invariance. Sparse connectivity: each neuron sees local region. Inductive bias for images."

Q24: What is the receptive field?
> "Region of input that affects a neuron. Small in early layers (local); grows in deeper layers. Stacked convs: receptive field grows. Determines how much context each neuron sees. Global receptive field at top of network."

Q25: Max pooling vs average pooling?
> "Max: take maximum in each window—keeps strongest activation; more common for classification. Average: mean—smoother; used in some architectures (e.g. global average pooling). Pooling reduces spatial size; provides invariance to small shifts."

Q26: What is a 1×1 convolution?
> "Convolution with kernel size 1. Mixes channels; doesn't change spatial size. Reduces channels (bottleneck); adds non-linearity. 'Network in network.' Used in GoogLeNet (Inception), ResNet. Cheap way to change depth."

Q27: What is padding in convolution?
> "Add zeros (or values) around input border. 'Same' padding: output size = input size. 'Valid': no padding; output shrinks. Preserves spatial dimensions; prevents losing edge information. Stride controls output size."

Q28: What is stride?
> "Step size of convolution. Stride 1: filter moves 1 pixel; dense output. Stride 2: subsample; output half size. Reduces computation and spatial dimensions. Alternative to pooling for downsampling."

Q29: What is a residual connection?
> "Add input to output: y = F(x) + x. Enables gradient flow; allows very deep networks. F learns residual (delta). Used in ResNet and Transformers. Requires F and x same shape—use 1×1 conv if needed."

Q30: Why do residual networks work?
> "Gradient can flow directly through identity path—no vanishing. Network can learn identity (F=0) if deeper layers aren't needed. Easier optimization. Empirically, very deep ResNets train well."

Q31: What is an RNN?
> "Recurrent Neural Network: hidden state passed to next step. Same weights across time. Processes sequences. Problem: vanishing/exploding gradient for long sequences. Used for temporal data before Transformers."

Q32: What is the vanishing gradient in RNNs?
> "Gradients multiplied over many time steps; shrink to near zero. Long-range dependencies are hard to learn. LSTM and GRU use gates to allow gradient flow. Or use attention (Transformers)."

Q33: What are the LSTM gates?
> "Forget gate: what to remove from cell state. Input gate: what to add. Output gate: what to output from cell state. Cell state: long-term memory; modified additively (no vanishing from multiplication). Enables learning long dependencies."

Q34: LSTM vs GRU?
> "GRU has 2 gates (reset, update); LSTM has 3 (forget, input, output). GRU is simpler, fewer parameters, often similar performance. LSTM has separate cell state; GRU combines hidden and cell. GRU can be faster to train."

Q35: What is attention in the context of RNNs?
> "Mechanism to weigh different parts of the input when producing output. E.g. in seq2seq: decoder attends to encoder hidden states; learns where to look. Precursor to self-attention in Transformers. Improves long sequences."

Q36: What is transfer learning?
> "Use a model trained on one task for another. Fine-tune last layers or entire network on your data. Saves data and compute. Common in vision (ImageNet) and NLP (BERT). Freeze early layers; train late layers typically."

Q37: What is fine-tuning?
> "Continue training a pre-trained model on your task. Full fine-tuning: all parameters. Partial: freeze some layers. Requires less data than training from scratch. Learning rate usually lower than training from scratch."

Q38: What is batch size and how does it affect training?
> "Number of samples per gradient update. Large: stable gradients, faster (GPU utilization), but can hurt generalization (sharp minima). Small: noisy gradients, sometimes better generalization, slower. Typical: 32, 64, 128. Tune with learning rate."

Q39: What is an epoch?
> "One pass through the entire training set. Multiple epochs: model sees data multiple times. Early stopping often uses validation loss per epoch. Epochs × batch_size × steps = total updates."

Q40: What is the train/validation/test split?
> "Train: fit model. Validation: tune hyperparameters, early stopping, model selection. Test: final evaluation, never used for decisions. Typical 70/15/15 or 80/10/10. Validation prevents overfitting to test set."

Q41: What is overfitting and how do you combat it?
> "Model memorizes training data; poor generalization. Solutions: more data, regularization (L1/L2, dropout), early stopping, data augmentation, simpler model. Monitor train vs validation loss—gap indicates overfitting."

Q42: What is underfitting?
> "Model too simple; can't capture patterns. High bias. Solutions: more capacity (layers, neurons), more features, less regularization, train longer. Train and validation loss both high."

Q43: What is hyperparameter tuning?
> "Choosing lr, batch size, architecture, regularization, etc. Methods: grid search, random search, Bayesian optimization. Use validation set. Expensive—each trial is a full training run. Automate with Optuna, Ray Tune."

Q44: What is the difference between batch, mini-batch, and stochastic gradient descent?
> "Batch GD: full dataset per update; stable, slow. Stochastic: one sample per update; fast, noisy. Mini-batch: small batch (e.g. 32); compromise. Mini-batch is standard—balances speed and stability."

Q45: What is the loss function?
> "Measures difference between prediction and target. MSE for regression; cross-entropy for classification. Model trained to minimize loss. Choose by task—e.g. BCE for binary, categorical CE for multi-class."

Q46: What is cross-entropy loss?
> "For classification: -Σ y log(ŷ). y is one-hot true label; ŷ is predicted probability. Penalizes confident wrong predictions. Standard with softmax output. Binary cross-entropy for binary classification."

Q47: What is the difference between training and inference?
> "Training: forward pass, compute loss, backprop, update weights. Inference: forward pass only; no gradient, no update. Inference is faster; use model.eval() and torch.no_grad() to disable dropout and save memory."

Q48: What is model.eval() vs model.train()?
> "train(): enables dropout, batch norm uses batch statistics. eval(): disables dropout, batch norm uses running statistics. Always use eval() for inference and validation. Critical for correct behavior."

Q49: What is GPU utilization?
> "Fraction of GPU compute used. Low utilization: data loading bottleneck, small batch, or model too small. Increase batch size, use DataLoader workers, or mixed precision. Monitor with nvidia-smi or profilers."

Q50: What is mixed precision training?
> "Use FP16 for most ops; FP32 for sensitive parts (loss scaling). Faster and less memory on modern GPUs. Automatic with PyTorch (AMP) or TensorFlow. Can 2× throughput; watch for numerical instability."

Q51: What is gradient accumulation?
> "Accumulate gradients over multiple batches before update. Simulates larger batch size with limited memory. For each mini-batch: forward, backward (gradients accumulate); every N batches: optimizer.step(), zero_grad."

Q52: What is layer normalization and when to use it?
> "Normalize across features for each sample (and optionally sequence positions). Doesn't depend on batch size. Used in Transformers, RNNs. Stabilizes training; allows variable batch/sequence length."

Q53: What is group normalization?
> "Normalize within groups of channels. Independent of batch size. Used when batch size is small (e.g. 2–4 in object detection). Alternative to batch norm for small batches."

Q54: What is the exploding/vanishing gradient in deep networks?
> "Vanishing: gradients → 0; common with sigmoid/tanh. Exploding: gradients → ∞; causes NaNs. Fix: ReLU, residual connections, batch norm, gradient clipping, careful init. Architecture choices matter."

Q55: How do you debug a model that won't train?
> "Check: loss decreasing? If not: lower lr, check data labels, verify forward pass. Gradients: are they zero or NaN? Add gradient logging. Overfitting on tiny batch? Model can memorize. Sanity check: train on single batch. Inspect data pipeline."

---

## Key Talking Points

- Non-linearity essential; ReLU avoids vanishing gradient.
- Backprop: chain rule; gradient flow critical.
- Regularization: dropout, batch norm, early stopping, augmentation.
- CNN: convolution, pooling, parameter sharing, translation invariance.
- RNN/LSTM: sequence modeling; gates address vanishing gradient.
- Optimizers: Adam default; SGD+momentum for some tasks.
- Batch size, learning rate, warmup; monitor train vs val loss.
