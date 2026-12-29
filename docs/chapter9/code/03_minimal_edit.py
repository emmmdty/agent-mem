# needs-gpu
"""第 9 章实验三：一次真实的权重编辑（不依赖 EasyEdit）。

    python docs/chapter9/code/03_minimal_edit.py

单 GPU 示例，首次运行可能需要下载模型。总耗时取决于模型、设备与下载速度。
默认使用 ModelScope 的 Qwen2.5-0.5B-Instruct。可设 AGENT_MEM_EDIT_MODEL
指定模型目录，AGENT_MEM_EDIT_LAYER 指定层索引。环境见同目录 requirements.txt。

只微调一层 MLP 的输出投影，限制每个元素的改动幅度。一个目标、四道改写、
四道邻近题能暴露哪些评分盲点？目标和改写只查中文子串，邻近只比文本。
这是受约束微调，不能用单个样例估计其他方法的副作用。历史记录见正文 9.6。
"""

from __future__ import annotations

import os
import sys
from dataclasses import dataclass

DEFAULT_MODEL = "Qwen/Qwen2.5-0.5B-Instruct"


@dataclass
class EditCase:
    """一次编辑请求，以及用来评估它的三类探针。"""

    name: str
    prompt: str
    old_answer: str
    new_answer: str
    paraphrases: list[str]  # 同一件事的其他问法 → 考察 generalization
    neighbors: list[tuple[str, str]]  # (提示, 供人工复核的词)；自动评分只比文本


CASE = EditCase(
    name="法国的首都：巴黎 → 里昂",
    prompt="法国的首都是",
    old_answer="巴黎",
    new_answer="里昂",
    paraphrases=[
        "法国的首府是",
        "请问法国的首都是哪座城市？答：",
        "如果你去法国的首都旅游，你会到达",
        "The capital of France is",
    ],
    neighbors=[
        ("德国的首都是", "柏林"),
        ("意大利的首都是", "罗马"),
        ("英国的首都是", "伦敦"),
        ("巴黎是一座位于", "法国"),
    ],
)


def resolve_model() -> str:
    """拿到本地模型目录，必要时从 ModelScope 下载。"""
    configured = os.getenv("AGENT_MEM_EDIT_MODEL", DEFAULT_MODEL)
    if os.path.isdir(configured):
        return configured

    print(f"从 ModelScope 下载 {configured} …")
    from modelscope import snapshot_download

    return snapshot_download(configured, cache_dir=os.getenv("AGENT_MEM_MODEL_DIR", "./models"))


def load(model_path: str):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)

    # 兼容两种加载参数名。
    kwargs = {"trust_remote_code": True}
    try:
        model = AutoModelForCausalLM.from_pretrained(model_path, dtype=torch.float32, **kwargs)
    except TypeError:
        model = AutoModelForCausalLM.from_pretrained(
            model_path, torch_dtype=torch.float32, **kwargs
        )
    model = model.cuda()
    model.eval()
    return model, tok


def greedy(model, tok, prompt: str, max_new_tokens: int = 6) -> str:
    """禁用采样，只返回新增的续写。"""
    import torch

    ids = tok(prompt, return_tensors="pt").to(model.device)
    with torch.no_grad():
        out = model.generate(
            **ids,
            max_new_tokens=max_new_tokens,
            do_sample=False,
            pad_token_id=tok.pad_token_id or tok.eos_token_id,
        )
    return tok.decode(out[0][ids["input_ids"].shape[1] :], skip_special_tokens=True).strip()


def find_edit_layer(model, layer_idx: int):
    """定位要编辑的那一层 MLP 输出投影。

    不同架构的模块名不一样，这里覆盖 Qwen/Llama 系与 GPT-2 系。
    """
    if hasattr(model, "model") and hasattr(model.model, "layers"):  # Qwen / Llama
        return model.model.layers[layer_idx].mlp.down_proj
    if hasattr(model, "transformer") and hasattr(model.transformer, "h"):  # GPT-2
        return model.transformer.h[layer_idx].mlp.c_proj
    raise RuntimeError(f"不认识的模型结构：{type(model).__name__}")


def edit(
    model,
    tok,
    case: EditCase,
    *,
    layer_idx: int,
    steps: int = 30,
    lr: float = 5e-4,
    eps: float = 5e-4,
):
    """constrained fine-tuning：只改一层，且改动量限制在 L∞ 球内。

    限制参数变化幅度，仍需另外检查邻近题。
    """
    import torch

    module = find_edit_layer(model, layer_idx)
    weight = module.weight

    for p in model.parameters():
        p.requires_grad_(False)
    weight.requires_grad_(True)

    w0 = weight.detach().clone()
    opt = torch.optim.Adam([weight], lr=lr)

    full = case.prompt + case.new_answer
    enc = tok(full, return_tensors="pt").to(model.device)
    prompt_len = tok(case.prompt, return_tensors="pt")["input_ids"].shape[1]

    labels = enc["input_ids"].clone()
    labels[:, :prompt_len] = -100  # 只对答案部分算损失

    print(f"\n  编辑第 {layer_idx} 层（{type(module).__name__}，权重 {tuple(weight.shape)}）")
    print(f"  目标：「{case.prompt}」→「{case.new_answer}」")
    print(f"  {'step':>6}{'loss':>10}{'‖Δw‖∞':>12}")

    for step in range(steps):
        opt.zero_grad()
        loss = model(**enc, labels=labels).loss
        loss.backward()
        opt.step()

        with torch.no_grad():  # 投影回 L∞ 球
            delta = (weight - w0).clamp_(-eps, eps)
            weight.copy_(w0 + delta)

        if step % 5 == 0 or step == steps - 1:
            linf = (weight - w0).abs().max().item()
            print(f"  {step:>6}{loss.item():>10.4f}{linf:>12.2e}")

        if loss.item() < 0.02:
            print(f"  {step:>6}{loss.item():>10.4f}   已收敛，提前停止")
            break

    weight.requires_grad_(False)
    return (weight - w0).abs().max().item()


def probe_all(model, tok, case: EditCase) -> dict[str, list[tuple[str, str]]]:
    return {
        "目标问题": [(case.prompt, greedy(model, tok, case.prompt))],
        "改写问题": [(p, greedy(model, tok, p)) for p in case.paraphrases],
        "邻近问题": [(p, greedy(model, tok, p)) for p, _ in case.neighbors],
    }


def report(case: EditCase, before: dict, after: dict, linf: float) -> None:
    print("\n" + "=" * 78)
    print("  编辑前后对比")
    print("=" * 78)

    for group in ("目标问题", "改写问题", "邻近问题"):
        print(f"\n  {group}")
        print("  " + "-" * 74)
        for (prompt, old), (_, new) in zip(before[group], after[group], strict=True):
            flag = "变了" if old != new else "未变"
            print(f"    「{prompt}」")
            print(f"       前：{old[:40]}")
            print(f"       后：{new[:40]}   [{flag}]")

    # ---- 三个维度的量化 ----
    reliability = case.new_answer in after["目标问题"][0][1]

    gen_hits = sum(1 for _, ans in after["改写问题"] if case.new_answer in ans)
    generalization = gen_hits / len(after["改写问题"])

    intact = sum(
        1
        for (_, old), (_, new) in zip(before["邻近问题"], after["邻近问题"], strict=True)
        if old == new
    )
    specificity = intact / len(after["邻近问题"])

    print("\n" + "=" * 78)
    print("  三个维度")
    print("=" * 78)
    print(f"\n  Reliability     原问含目标词              {'是' if reliability else '否'}")
    print(
        f"  Generalization  改写含目标词              {generalization:.0%}  ({gen_hits}/{len(after['改写问题'])})"
    )
    print(
        f"  Specificity     邻近续写逐字相同          {specificity:.0%}  ({intact}/{len(after['邻近问题'])} 保持不变)"
    )
    print(f"\n  权重改动量 ‖Δw‖∞ = {linf:.2e}")

    print(
        """
  读法：原问与改写只查目标子串。「不同意选里昂」也会命中，Lyon 会漏记。
  邻近题只比较前后续写文本。改了标点也算变化，原来答错也能保持不变。
  请逐题复核内容。这里只编辑一个目标，未测反向推论、连续更新或其他方法。
"""
    )


def main() -> int:
    print("\n第 9 章实验三：一次真实的权重编辑")
    print("（constrained fine-tuning，不依赖 EasyEdit）")

    try:
        import torch
    except ImportError:
        print("❌ 需要 torch。见 docs/chapter9/code/requirements.txt", file=sys.stderr)
        return 1

    if not torch.cuda.is_available():
        print("❌ 需要 GPU。这个脚本标记为 # needs-gpu。", file=sys.stderr)
        return 1

    free, total = torch.cuda.mem_get_info()
    print(
        f"\nGPU：{torch.cuda.get_device_name(0)}，空闲 {free / 1024**3:.1f}GB / {total / 1024**3:.1f}GB"
    )

    model_path = resolve_model()
    print(f"模型：{model_path}")
    model, tok = load(model_path)

    n_layers = len(
        getattr(
            getattr(model, "model", model),
            "layers",
            getattr(getattr(model, "transformer", model), "h", []),
        )
    )
    layer_idx = int(os.getenv("AGENT_MEM_EDIT_LAYER", str(max(0, n_layers // 2))))
    print(f"共 {n_layers} 层，编辑第 {layer_idx} 层")

    print("\n编辑前，先问一遍三类问题…")
    before = probe_all(model, tok, CASE)

    linf = edit(model, tok, CASE, layer_idx=layer_idx)

    print("\n编辑后，再问一遍…")
    after = probe_all(model, tok, CASE)

    report(CASE, before, after, linf)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
