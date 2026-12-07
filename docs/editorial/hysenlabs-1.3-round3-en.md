# English working translation - round 3 additions

Draft, not a complete English edition.

### Insert in 2.6

For regression, mean squared error (MSE) averages the squared differences between predictions and targets. For classification, cross-entropy penalises low probability assigned to the correct class: -log(p). For ten equiprobable classes, loss is approximately 2.303, a reference for a uniform distribution rather than a compulsory starting value. PyTorch CrossEntropyLoss expects logits, not probabilities produced by softmax. [S93].

A tensor is a multidimensional numerical structure. A batch groups examples processed at a step, while an epoch is a pass through the training dataset. After computing the prediction and loss, reset previously accumulated gradients unless accumulation is intended, compute new gradients and call the optimiser. Feature standardisation may help optimisation; fit its parameters only on the training data.

To limit overfitting, consider more representative data, regularisation, dropout and validation-based early stopping. Do not tune hyperparameters using the final test set. A seed aids reproducibility but does not guarantee numerical identity across platforms. In the Hysen Labs overfitting lesson, enlarging the training dataset was more useful than some regularisation methods in the particular experimental configuration. [S60].

### Insert in 2.7

Transformer decoder blocks commonly combine causal attention, feed-forward transformations, residual connections and normalisation. Feed-forward layers transform each token representation; attention enables information exchange between positions. The residual connection x + f(x) gives gradients a direct path without guaranteeing stable training. LayerNorm normalises selected representation dimensions and may apply learned parameters; final outputs need not have exactly zero mean and unit variance. [S01, S94].

RoPE (Rotary Position Embedding) introduces position through rotations of query and key components. The dot product of rotated vectors incorporates relative positional information. This method does not guarantee extrapolation to unlimited sequence lengths. [S95].

### Insert in 2.9

Pretraining and post-training have different objectives. Supervised fine-tuning (SFT) adapts a model using examples of desired behaviour. Conversational data requires a compatible chat template; some implementations allow loss to be calculated only on response tokens. RLHF may use human preferences to train a reward model before optimising the policy. DPO (Direct Preference Optimization) optimises preferences expressed through preferred/rejected pairs against a reference model without separately training a reward model in its standard formulation. These approaches are not compulsory steps for every LLM. [S96, S97, S98].

The Hysen Labs LoRA experiment reported a changed assistant identity but also unintended transfer of response language and a new error on an HTTP question. No particular proportion of trainable parameters is thereby shown to be safe. Evaluate base and adapted models on target tasks, different languages and previous tasks. Record the base-model revision, tokenizer, chat template, adapter configuration and authorised data provenance. [S60].

### Insert in 15.2

Files such as AGENTS.md can organise persistent software-project instructions: build and test commands, editable areas, conventions and operations requiring approval. Loading order and precedence depend on the tool. Instructions are context, not a sandbox: enforce restrictions through permissions, isolation, branch protection and CI checks. Do not include passwords or API keys. [S99].

### Insert in 21.2

AI coding tools can provide editor completion, chat, an IDE-integrated agent or a CLI agent. These categories overlap; they are not compulsory maturity stages. Choose access independently of the interface. For multi-file changes, work on an isolated branch, inspect the actual diff and retain acceptance tests that are not rewritten merely because the implementation fails them. A zero exit code establishes only that the executed checks passed, not overall product security or completeness. [S60].

### Insert in 22.11

A final project should be reproducible by someone else. Retain dependency versions, authorised test data, exact commands, secret-free configurations, limitations and execution evidence. Someone unfamiliar with the project can attempt reproduction using only the documentation. Label non-reproducible results and do not confuse a local prototype with a production-ready service. [S60].

## Glossary additions

- **Batch:** A group of examples processed at a step.
- **Cross-entropy:** A loss function penalising low probability assigned to the target.
- **DPO (Direct Preference Optimization):** Preference tuning using preferred/rejected pairs without a separately trained reward model in the standard formulation.
- **Dropout:** Regularisation through random masking of activations during training.
- **Early stopping:** Stopping training according to a predetermined criterion, often on validation data.
- **Epoch:** One pass through the training dataset.
- **LayerNorm:** Normalisation over selected dimensions with an optional learned affine transformation.
- **MSE (Mean Squared Error):** Mean squared difference between predictions and targets.
- **RoPE (Rotary Position Embedding):** Position encoding through rotations of query and key vectors.
- **SFT (Supervised Fine-Tuning):** Supervised adaptation using examples.
- **Tensor:** A multidimensional numerical structure including scalars, vectors and matrices.

## References

- **[S93]** PyTorch (n.d.). *CrossEntropyLoss.* https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html (accessed 7 December 2026).
- **[S94]** PyTorch (n.d.). *LayerNorm.* https://docs.pytorch.org/docs/stable/generated/torch.nn.LayerNorm.html (accessed 7 December 2026).
- **[S95]** Su, J. et al. (2021). *RoFormer: Enhanced Transformer with Rotary Position Embedding.* https://arxiv.org/abs/2104.09864 (accessed 7 December 2026).
- **[S96]** Ouyang, L. et al. (2022). *Training language models to follow instructions with human feedback.* https://arxiv.org/abs/2203.02155 (accessed 7 December 2026).
- **[S97]** Rafailov, R. et al. (2023). *Direct Preference Optimization: Your Language Model is Secretly a Reward Model.* https://arxiv.org/abs/2305.18290 (accessed 7 December 2026).
- **[S98]** Hugging Face (n.d.). *TRL: SFT Trainer.* https://huggingface.co/docs/trl/en/sft_trainer (accessed 7 December 2026).
- **[S99]** AGENTS.md (n.d.). *AGENTS.md.* https://agents.md/ (accessed 7 December 2026).
