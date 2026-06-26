#!/usr/bin/env python3
import argparse
import html
import json
import re
from pathlib import Path


SKILL_DIR = Path(__file__).resolve().parents[1]
TEMPLATE_PATH = SKILL_DIR / "assets" / "starter-template.html"


ZH_COPY = {
    "level": "AI 互动课",
    "objective": "通过一个可操作的动态模型，先建立直觉，再连接到真实 AI 系统里的术语和变量。",
    "concept_title": "先抓住核心直觉",
    "concept_copy": "这个页面把抽象概念拆成可观察的状态。移动右侧滑块，观察信号、噪声、输出信心如何一起变化。",
    "card_1_title": "输入",
    "card_1_copy": "模型接收数据、问题、上下文或 token。输入质量会影响后续所有步骤。",
    "card_2_title": "变换",
    "card_2_copy": "模型把输入转成内部表示，并通过权重、注意力或检索等机制提取有用信号。",
    "card_3_title": "输出",
    "card_3_copy": "输出不是凭空出现的答案，而是当前信号、噪声和目标共同作用的结果。",
    "play_title": "动手调一调",
    "check_title": "快速检查",
    "recap_title": "带走这三件事",
    "control_title": "实验控制台",
    "slider_1": "有效信号",
    "slider_2": "噪声/干扰",
    "metric_1": "清晰度",
    "metric_2": "信心",
    "live_note": "移动滑块，观察模型状态怎样变化。",
    "primary_action": "增强信号",
    "secondary_action": "重置",
    "note_high": "信号足够强，系统更容易形成稳定判断。真实模型里，这通常对应更相关的上下文、更清晰的特征或更好的训练数据。",
    "note_mid": "模型能看到一些模式，但仍会受到噪声影响。很多 AI 工程工作都在提升这个区间的可靠性。",
    "note_low": "噪声压过信号时，输出会变得不稳定。此时更应该改进数据、检索、提示或评价方法。",
    "recap_1": "AI 系统的输出来自输入信号、模型变换和目标约束的共同作用。",
    "recap_2": "交互式观察比死记定义更适合理解抽象机制。",
    "recap_3": "继续学习时，把每个新概念都问成：输入是什么、状态如何变化、输出如何被评价。",
}


EN_COPY = {
    "level": "AI Interactive Lesson",
    "objective": "Build intuition first, then connect it to the variables and terms used in real AI systems.",
    "concept_title": "Start With The Core Intuition",
    "concept_copy": "This page turns an abstract idea into visible state. Move the sliders and watch signal, noise, and confidence change together.",
    "card_1_title": "Input",
    "card_1_copy": "The model receives data, a question, context, or tokens. Input quality shapes everything downstream.",
    "card_2_title": "Transform",
    "card_2_copy": "The model turns input into internal representations and extracts useful signal through weights, attention, or retrieval.",
    "card_3_title": "Output",
    "card_3_copy": "The answer is not magic; it reflects the current signal, noise, and objective.",
    "play_title": "Try The Simulation",
    "check_title": "Quick Check",
    "recap_title": "Three Takeaways",
    "control_title": "Experiment Console",
    "slider_1": "Useful signal",
    "slider_2": "Noise/interference",
    "metric_1": "Clarity",
    "metric_2": "Confidence",
    "live_note": "Move the sliders to watch the model state change.",
    "primary_action": "Boost signal",
    "secondary_action": "Reset",
    "note_high": "The signal is strong enough for a stable judgment. In real systems, this often means more relevant context, clearer features, or better data.",
    "note_mid": "The model sees some pattern, but noise still matters. Much of AI engineering improves reliability in this middle zone.",
    "note_low": "When noise overwhelms signal, output becomes unstable. Improve data, retrieval, prompts, or evaluation before trusting the result.",
    "recap_1": "AI output comes from input signal, model transformations, and objective constraints.",
    "recap_2": "Interactive observation is often better than memorizing definitions.",
    "recap_3": "For each new concept, ask: what is the input, how does state change, and how is output judged?",
}


QUIZ_ZH = [
    {
        "question": "调高有效信号通常会带来什么变化？",
        "answers": ["输出更稳定", "模型完全不需要数据", "噪声一定变成 0"],
        "correct": 0,
    },
    {
        "question": "学习一个 AI 概念时，最值得观察的是什么？",
        "answers": ["术语有多长", "状态如何随输入和参数变化", "页面颜色是否复杂"],
        "correct": 1,
    },
    {
        "question": "如果噪声很高，合理的工程动作是什么？",
        "answers": ["盲目相信输出", "改进数据、检索或评价", "删除所有控制变量"],
        "correct": 1,
    },
]


QUIZ_EN = [
    {
        "question": "What does increasing useful signal usually do?",
        "answers": ["Makes output more stable", "Removes the need for data", "Forces noise to zero"],
        "correct": 0,
    },
    {
        "question": "What is worth observing when learning an AI concept?",
        "answers": ["How long the terms are", "How state changes with inputs and parameters", "How complex the colors are"],
        "correct": 1,
    },
    {
        "question": "If noise is high, what is a reasonable engineering response?",
        "answers": ["Trust the output blindly", "Improve data, retrieval, or evaluation", "Delete all control variables"],
        "correct": 1,
    },
]


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")
    return slug or "ai-lesson"


def fill_template(topic: str, language: str) -> str:
    copy = ZH_COPY if language == "zh" else EN_COPY
    quiz = QUIZ_ZH if language == "zh" else QUIZ_EN
    lang_code = "zh-CN" if language == "zh" else "en"
    replacements = {
        "LANG_CODE": lang_code,
        "TOPIC": html.escape(topic),
        "LEVEL_LABEL": copy["level"],
        "OBJECTIVE": copy["objective"],
        "CONCEPT_TITLE": copy["concept_title"],
        "CONCEPT_COPY": copy["concept_copy"],
        "CARD_1_TITLE": copy["card_1_title"],
        "CARD_1_COPY": copy["card_1_copy"],
        "CARD_2_TITLE": copy["card_2_title"],
        "CARD_2_COPY": copy["card_2_copy"],
        "CARD_3_TITLE": copy["card_3_title"],
        "CARD_3_COPY": copy["card_3_copy"],
        "PLAY_TITLE": copy["play_title"],
        "CHECK_TITLE": copy["check_title"],
        "RECAP_TITLE": copy["recap_title"],
        "CONTROL_TITLE": copy["control_title"],
        "SLIDER_1_LABEL": copy["slider_1"],
        "SLIDER_2_LABEL": copy["slider_2"],
        "METRIC_1_LABEL": copy["metric_1"],
        "METRIC_2_LABEL": copy["metric_2"],
        "LIVE_NOTE": copy["live_note"],
        "PRIMARY_ACTION": copy["primary_action"],
        "SECONDARY_ACTION": copy["secondary_action"],
        "NOTE_HIGH": copy["note_high"],
        "NOTE_MID": copy["note_mid"],
        "NOTE_LOW": copy["note_low"],
        "RECAP_1": copy["recap_1"],
        "RECAP_2": copy["recap_2"],
        "RECAP_3": copy["recap_3"],
        "QUIZ_JSON": json.dumps(quiz, ensure_ascii=False),
    }
    text = TEMPLATE_PATH.read_text(encoding="utf-8")
    for key, value in replacements.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a single-file interactive HTML lesson for an AI topic.")
    parser.add_argument("--topic", required=True, help="AI concept to teach, such as 'Transformer Attention'.")
    parser.add_argument("--output", help="Output HTML path. Defaults to ./<topic-slug>.html")
    parser.add_argument("--language", choices=["zh", "en"], default="zh", help="Lesson language.")
    args = parser.parse_args()

    output = Path(args.output) if args.output else Path.cwd() / f"{slugify(args.topic)}.html"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(fill_template(args.topic, args.language), encoding="utf-8")
    print(output.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
