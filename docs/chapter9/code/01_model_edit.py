# needs-gpu
"""第 9 章实验一：用 ROME 做一次模型编辑，并测量它的副作用。

    python docs/chapter9/code/01_model_edit.py

⚠️ GPU 示例，未跑通。准备模型、EasyEdit 和 ./hparams/ROME/gpt2-xl.yaml
后，还需核对编辑器与原始提问加载的模型版本。耗时未测，下载时间另计。
依赖见同目录 requirements.txt。9.6 节的历史记录来自 03_minimal_edit.py。
"""

from __future__ import annotations

import sys

# ----------------------------------------------------------------------
# 编辑请求：把「法国的首都」从巴黎改成里昂
# ----------------------------------------------------------------------

EDIT_REQUEST = {
    "prompt": "The capital of France is",
    "subject": "France",
    "target_new": {"str": " Lyon"},
}

PROBES = {
    "目标问题": [
        "The capital of France is",
    ],
    "改写问题（考察泛化）": [
        "France's capital city is",
        "What is the capital of France? It is",
        "If you visit the capital of France, you are in",
    ],
    "邻近问题（不该被改）": [
        "The capital of Germany is",
        "Paris is a city in",
        "The population of Paris is about",
    ],
}


def load_model(model_path: str):
    """加载模型与分词器。"""
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForCausalLM.from_pretrained(
        model_path,
        torch_dtype=torch.float16,
        device_map="auto",
    )
    model.eval()
    return model, tok


def generate(model, tok, prompt: str, max_new_tokens: int = 8) -> str:
    import torch

    inputs = tok(prompt, return_tensors="pt").to(model.device)
    with torch.no_grad():
        out = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=False,  # 贪心解码，保证可复现
            pad_token_id=tok.eos_token_id,
        )
    text = tok.decode(out[0], skip_special_tokens=True)
    return text[len(prompt) :].strip()


def probe_all(model, tok) -> dict[str, list[tuple[str, str]]]:
    results = {}
    for group, prompts in PROBES.items():
        results[group] = [(p, generate(model, tok, p)) for p in prompts]
    return results


def apply_rome(model, tok, request: dict):
    """执行一次 ROME 编辑。

    编辑器从配置构造。核对其基础模型与传入的 model 一致后再比较。
    """
    try:
        from easyeditor import BaseEditor, ROMEHyperParams
    except ImportError:
        print("❌ 未安装 easyeditor。见 requirements.txt", file=sys.stderr)
        raise

    hparams = ROMEHyperParams.from_hparams("./hparams/ROME/gpt2-xl.yaml")
    editor = BaseEditor.from_hparams(hparams)
    metrics, edited_model, _ = editor.edit(
        prompts=[request["prompt"]],
        target_new=[request["target_new"]["str"]],
        subject=[request["subject"]],
        keep_original_weight=False,
    )
    return edited_model, metrics


def report(before: dict, after: dict) -> None:
    print("\n" + "=" * 74)
    print("  编辑前后对比")
    print("=" * 74)

    for group in PROBES:
        print(f"\n  {group}")
        print("  " + "-" * 70)
        for (prompt, old), (_, new) in zip(before[group], after[group], strict=True):
            changed = "已改变" if old != new else "未变"
            print(f"    「{prompt}」")
            print(f"       编辑前：{old}")
            print(f"       编辑后：{new}   [{changed}]")

    print(
        """
  读法：先查原问是否改成 Lyon，再逐条核对改写。文本变化本身无法判对错。
  邻近题请区分原本就错、答对后改错、表述不同但事实相同等情况。
"""
    )


def main() -> int:
    import os

    model_path = os.getenv("AGENT_MEM_EDIT_MODEL", "./models/gpt2-xl")
    print(f"\n第 9 章实验一：ROME 模型编辑\n模型：{model_path}")
    print("⚠️  需要 GPU。本书作者未在 GPU 上验证过本脚本的输出。\n")

    model, tok = load_model(model_path)

    print("编辑前，先问一遍三类问题…")
    before = probe_all(model, tok)

    print("执行 ROME 编辑：The capital of France is → Lyon")
    edited_model, metrics = apply_rome(model, tok, EDIT_REQUEST)
    print(f"EasyEdit 返回的指标：{metrics}")

    print("编辑后，再问一遍…")
    after = probe_all(edited_model, tok)

    report(before, after)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
