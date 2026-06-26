# Learn AI Dynamic HTML

`learn-ai-dynamic-html` is a Codex Skill for creating interactive, single-file HTML lessons that teach AI concepts through simulations, diagrams, sliders, quizzes, and step-by-step visual explanations.

It is designed for learning topics such as Multi-Agent systems, Transformer attention, embeddings, RAG, diffusion models, evaluation, fine-tuning, and agentic workflows.

## What It Does

- Generates offline-friendly dynamic HTML lessons.
- Uses inline CSS and JavaScript so lessons can be opened directly in a browser.
- Encourages four lesson modes: Concept, Play, Check, and Recap.
- Includes a reusable Python scaffold generator.
- Includes example lessons for Multi-Agent Systems and Transformer Attention.

## Repository Layout

```text
.
├── skill/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   ├── assets/starter-template.html
│   ├── references/lesson-patterns.md
│   └── scripts/create_ai_lesson.py
└── examples/
    ├── multi-agent-systems.html
    └── transformer-attention-demo.html
```

## Install Locally

Copy the skill folder into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R skill ~/.codex/skills/learn-ai-dynamic-html
```

Then ask Codex:

```text
Use $learn-ai-dynamic-html to teach me Multi-Agent systems with an interactive HTML lesson.
```

## Generate A Starter Lesson

```bash
python3 skill/scripts/create_ai_lesson.py \
  --topic "Transformer Attention" \
  --output ./transformer-attention.html \
  --language zh
```

The generated file is a starter. Customize the HTML, CSS, and JavaScript for the target concept.

## Examples

Open these files directly in a browser:

- `examples/multi-agent-systems.html`
- `examples/transformer-attention-demo.html`

## License

MIT
