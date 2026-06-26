# AI Dynamic HTML Lesson Patterns

Use this reference to pick a compact interaction that teaches an AI concept by making the hidden process visible.

## Pattern Checklist

For each lesson, include:

1. One-sentence intuition.
2. A visible state that changes when the learner acts.
3. Controls that map to real AI variables.
4. Immediate feedback.
5. A short quiz or challenge.
6. A recap that names the transferable idea.

## Concept-To-Interaction Map

### Gradient Descent

- Visual: 2D loss curve or contour landscape.
- Controls: learning rate, starting point, step count.
- Interaction: animate a point moving downhill and draw the loss history.
- Key lesson: optimization is iterative and step size matters.

### Neural Network Basics

- Visual: input nodes, hidden layer, output node.
- Controls: weights, bias, activation function.
- Interaction: update edge thickness and output in real time.
- Key lesson: networks transform inputs through weighted combinations and nonlinearities.

### Embeddings

- Visual: 2D scatterplot of words, documents, or products.
- Controls: query text/card, similarity metric toggle.
- Interaction: highlight nearest neighbors and show similarity scores.
- Key lesson: semantic similarity becomes geometric proximity.

### Attention

- Visual: token row plus attention heatmap.
- Controls: selected query token, temperature/sharpness, head selector.
- Interaction: hover or select tokens to show where attention flows.
- Key lesson: each token gathers context by weighting other tokens.

### Transformer Block

- Visual: staged pipeline with tokens flowing through attention, residuals, normalization, and MLP.
- Controls: step-through button, layer depth slider.
- Interaction: animate one token representation changing at each stage.
- Key lesson: transformers repeatedly mix information across tokens and refine representations.

### RAG

- Visual: query, chunk list, ranked retrieval, context window, final answer.
- Controls: top-k slider, chunk size slider, relevance threshold.
- Interaction: show which chunks enter context and how the answer changes.
- Key lesson: retrieval quality shapes generation quality.

### Fine-Tuning

- Visual: base model behavior before and after examples.
- Controls: training examples, epochs, learning rate.
- Interaction: simulate changing model preference or classification boundary.
- Key lesson: fine-tuning shifts behavior using targeted examples.

### Diffusion Models

- Visual: timeline from noise to structured output.
- Controls: denoising step, guidance strength, noise schedule.
- Interaction: reveal progressively clearer placeholder imagery or abstract patterns.
- Key lesson: generation can be framed as iterative denoising guided by a learned signal.

### Agents

- Visual: loop of goal, plan, tool call, observation, memory, final response.
- Controls: enable/disable tools, memory toggle, max steps.
- Interaction: step through a task trace and inspect decisions.
- Key lesson: agents combine model reasoning with external actions and feedback.

### Evaluation

- Visual: confusion matrix, ROC-like threshold curve, example predictions.
- Controls: decision threshold, class balance.
- Interaction: update precision, recall, F1, and matrix counts.
- Key lesson: model quality depends on the metric and operating point.

## Page Structure

Prefer this structure for single-file lessons:

- Header: topic, level, brief learning objective.
- Mode tabs: Concept, Play, Check, Recap.
- Main visual: large and interactive.
- Side panel: controls and live explanation.
- Quiz panel: immediate correctness feedback.

## Writing Style

- Start with intuition, then name the technical term.
- Use short labels directly on diagrams.
- Prefer examples over formal definitions.
- Include formulas only when the interaction already makes them meaningful.
- In Chinese lessons, keep terminology bilingual when useful: "注意力权重 attention weights".
