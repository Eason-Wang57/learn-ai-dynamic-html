---
name: learn-ai-dynamic-html
description: Create interactive, single-file dynamic HTML lessons for learning artificial intelligence concepts. Use when the user wants to learn, explain, visualize, teach, practice, or review AI/ML/deep learning topics through browser-based simulations, diagrams, sliders, animations, quizzes, flashcards, or step-by-step demos, especially for concepts such as neural networks, gradient descent, transformers, attention, embeddings, diffusion models, agents, RAG, fine-tuning, evaluation, or model deployment.
---

# Learn AI With Dynamic HTML

## Goal

Build a self-contained HTML learning artifact that makes an AI concept visible, interactive, and testable. Prefer one polished lesson that the user can open immediately in a browser over a long static explanation.

## Default Workflow

1. Identify the learner's target concept, level, and language from the request. If unclear, assume Chinese, beginner-to-intermediate, and focus on intuition before math.
2. Choose one interactive mental model for the concept. Examples: sliders for hyperparameters, draggable tokens for attention, animated loss curves for optimization, searchable cards for embeddings, node graphs for neural networks.
3. Generate a single `.html` file unless the user asks for a larger app. Keep CSS and JavaScript inline so the lesson can be opened directly.
4. Include four learning modes in the page when useful:
   - Concept: short explanation and labeled visual.
   - Play: interactive simulation with controls.
   - Check: 3-5 quick quiz questions with instant feedback.
   - Recap: concise takeaways and next concepts.
5. Use `scripts/create_ai_lesson.py` to create a strong starter file, then customize the topic-specific explanation, data, visuals, and interactions.
6. Verify the generated HTML exists and can be opened locally. For substantial pages, run a local server or use a browser screenshot workflow if available.

## HTML Design Rules

- Use semantic HTML, modern CSS, and vanilla JavaScript by default.
- Keep the first screen as the actual learning experience, not a landing page.
- Avoid external CDNs unless the user explicitly wants them; offline-friendly pages are preferred.
- Use responsive layouts that work on mobile and desktop.
- Make controls obvious: sliders for numeric parameters, toggles for binary states, tabs for modes, buttons for actions.
- Keep text concise and close to the visual it explains.
- Use SVG, Canvas, or DOM elements for dynamic diagrams. Prefer SVG for labeled conceptual diagrams and Canvas for particle-like or continuous simulations.
- Add accessibility basics: clear labels, keyboard-friendly buttons, sufficient contrast, and visible focus states.

## AI Lesson Pattern Selection

Read `references/lesson-patterns.md` when choosing a pattern for a concept or when the topic needs a richer interaction design.

Common mappings:

- Gradient descent: loss landscape, learning-rate slider, animated parameter point, convergence chart.
- Neural networks: layer diagram, activation toggles, weight sliders, live output value.
- Embeddings: 2D map, similarity search, nearest-neighbor highlighting.
- Attention/Transformers: token grid, attention heatmap, query-key-value walkthrough.
- RAG: document chunks, retrieval ranking, context assembly, answer generation trace.
- Diffusion: noise-to-image stages, denoising slider, schedule visualization.
- Agents: tool-use state machine, planning trace, memory/tool panels.
- Evaluation: confusion matrix, threshold slider, precision/recall tradeoff.

## Starter Generator

Use the bundled script:

```bash
python3 /Users/eason/.codex/skills/learn-ai-dynamic-html/scripts/create_ai_lesson.py \
  --topic "Transformer Attention" \
  --output /path/to/transformer-attention.html \
  --language zh
```

Then edit the generated file to add topic-specific visuals and lesson logic. The script is a scaffold, not the final answer.

## Delivery

Give the user the absolute path to the generated HTML file. If a dev server is started, include the local URL. Briefly name the core interaction so the user knows what to try first.
