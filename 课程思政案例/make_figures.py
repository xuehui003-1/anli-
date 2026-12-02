# -*- coding: utf-8 -*-
"""生成案例文档所需的统计图/示意图（中文）→ 课程思政案例/图/*.png
（图1 深州蜜桃合成图、图6 范式截图裁剪、图8—图11 为照片，另行准备）"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import mplfonts

FONT_DIR = os.path.join(os.path.dirname(mplfonts.__file__), "fonts")
for f in ("NotoSansCJKsc-Regular.otf", "NotoSerifCJKsc-Regular.otf"):
    p = os.path.join(FONT_DIR, f)
    if os.path.exists(p):
        font_manager.fontManager.addfont(p)
plt.rcParams["font.family"] = "Noto Sans CJK SC"
plt.rcParams["axes.unicode_minus"] = False

OUT = "课程思政案例/图"
os.makedirs(OUT, exist_ok=True)
DPI = 220
BLUE, ORANGE, GREEN, GRAY, RED = "#2F5597", "#ED7D31", "#70AD47", "#7F7F7F", "#C00000"


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("saved", name)


# ---------- 图1 成本性态的三种类型 ----------
fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.0))
x = np.linspace(0, 10, 100)
titles = ["固定成本", "变动成本", "混合成本"]
lines = [np.full_like(x, 4.0), 1.2 * x, 2.5 + 0.8 * x]
notes = ["一定业务量范围内不随业务量变化", "随业务量成正比例变化", "兼有固定与变动两种性态"]
for ax, t, y, n in zip(axes, titles, lines, notes):
    ax.plot(x, y, color=BLUE, lw=2.2)
    ax.set_title(t, fontsize=13, fontweight="bold", pad=8)
    ax.text(0.5, -0.30, n, transform=ax.transAxes, ha="center", va="top", fontsize=9.5, color="#404040")
    ax.set_xlabel("业务量", fontsize=10)
    ax.set_ylabel("成本", fontsize=10)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlim(0, 10); ax.set_ylim(0, 13)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.annotate("", xy=(10, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="black", lw=1))
    ax.annotate("", xy=(0, 13), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="black", lw=1))
axes[0].text(0.3, 4.4, "固定成本总额不随业务量变化", ha="left", va="bottom", fontsize=9, color=BLUE)
axes[1].text(9.6, 1.2 * 9.6, "单位变动成本保持不变", ha="right", va="bottom", fontsize=9, color=BLUE)
axes[2].text(9.6, 2.5 + 0.8 * 9.6, "可用高低点法分解", ha="right", va="bottom", fontsize=9, color=BLUE)
fig.subplots_adjust(wspace=0.25)
save(fig, "图3_成本性态的三种类型.png")

# ---------- 图2 本量利分析图（教学模拟数据） ----------
FC, VC, P = 1020.0, 16.1, 22.0
q = np.linspace(0, 700, 400)
tc = FC + VC * q
rev = P * q
bep = FC / (P - VC)
fig, ax = plt.subplots(figsize=(8.6, 4.6))
ax.plot(q, rev, color=GREEN, lw=2.2, label="寄递收入（22元/箱）")
ax.plot(q, tc, color=BLUE, lw=2.2, label="总成本（1020＋16.1×业务量）")
ax.axhline(FC, color=GRAY, lw=1.4, ls="--", label="固定成本（1020元/天）")
ax.fill_between(q, rev, tc, where=(rev < tc), color=RED, alpha=0.08, label="亏损区")
ax.fill_between(q, rev, tc, where=(rev > tc), color=GREEN, alpha=0.10, label="盈利区")
ax.plot([bep], [P * bep], "o", color=ORANGE, ms=8, zorder=5)
ax.annotate(f"保本点≈{bep:.0f}箱/天\n（收入≈成本≈{P*bep:,.0f}元）", xy=(bep, P * bep),
            xytext=(bep + 60, P * bep - 2600), fontsize=9.5, color=ORANGE,
            arrowprops=dict(arrowstyle="->", color=ORANGE))
for qq, lab in ((100, "淡季日收寄100箱\n单位成本26.3元"), (600, "旺季日收寄600箱\n单位成本17.8元")):
    ax.axvline(qq, color=GRAY, lw=0.9, ls=":")
    ax.text(qq, 14300, lab, ha="center", va="top", fontsize=9, color="#404040",
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#BFBFBF"))
ax.set_xlim(0, 700); ax.set_ylim(0, 15000)
ax.set_xlabel("日收寄量（箱/天）", fontsize=10.5)
ax.set_ylabel("金额（元/天）", fontsize=10.5)
ax.set_title("深州某桃园收寄点本量利分析图（教学模拟数据）", fontsize=12.5, fontweight="bold", pad=10)
ax.grid(True, ls=":", alpha=0.5)
ax.legend(fontsize=9, loc="lower right", frameon=False)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "图4_本量利分析图.png")

# ---------- 图3 不同降本措施下的保本点对比 ----------
labels = ["基准方案", "A 客货邮\n融合", "B 共同配送\n（邮快合作）", "C 分拣前置\n集包直发", "D 专用\n包装箱", "E 数字化\n路径优化", "A+B+C+E\n组合实施"]
beps = [173, 138, 132, 159, 176, 169, 97]
colors = [GRAY] + [BLUE] * 5 + [ORANGE]
fig, ax = plt.subplots(figsize=(9.6, 4.3))
bars = ax.bar(labels, beps, color=colors, width=0.62)
for b, v in zip(bars, beps):
    ax.text(b.get_x() + b.get_width() / 2, v + 3, f"{v}箱/天", ha="center", va="bottom", fontsize=9.5)
ax.axhline(173, color=GRAY, lw=1.0, ls="--")
ax.text(2.5, 177, "基准保本量173箱/天", ha="center", va="bottom", fontsize=9, color=GRAY)
ax.set_ylim(0, 205)
ax.set_ylabel("保本量（箱/天）", fontsize=10.5)
ax.set_title("不同降本措施下的保本点对比（基于附表2、附表3教学模拟数据）", fontsize=12.5, fontweight="bold", pad=10)
ax.tick_params(axis="x", labelsize=9.5)
ax.grid(True, axis="y", ls=":", alpha=0.5)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "图5_不同降本措施下的保本点对比.png")

# ---------- 图4 农村寄递物流政策脉络 ----------
events = [
    (2014, "国家邮政局启动\n“快递下乡”工程", 1),
    (2016, "中央一号文件首提\n“实施‘快递下乡’工程”", -1),
    (2020, "《快递进村三年行动\n方案（2020—2022年）》", 1),
    (2022, "中央一号文件提出\n实施“快递进村”工程", -1),
    (2024, "中央一号文件：健全县乡村物流配送体系\n国家邮政局实施“一村一站”工程", 2),
    (2025, "一号文件：推进农村客货邮\n融合发展，深化快递进村", -1),
    (2026, "“十五五”首个一号文件：设施共建共享、\n客货邮融合、共同配送、深化快递进村", 1),
]
fig, ax = plt.subplots(figsize=(12.2, 4.2))
ax.axhline(0, color=BLUE, lw=2.4, xmin=0.01, xmax=0.96)
for yr, txt, side in events:
    ax.plot([yr], [0], "o", color=ORANGE if side == 1 else BLUE, ms=9, zorder=5, clip_on=False)
    up = side > 0
    ax.text(yr, 0.15 if up else -0.15, str(yr), ha="center", va="bottom" if up else "top",
            fontsize=11, fontweight="bold", color="#333333")
    level = 0.85 if abs(side) == 1 else 1.75
    ax.text(yr, level * (1 if up else -1), txt, ha="center", va="bottom" if up else "top", fontsize=8.4,
            color="#404040", bbox=dict(boxstyle="round,pad=0.3", fc="#F2F6FC", ec="#B4C7E7"))
ax.set_xlim(2013.2, 2028.2); ax.set_ylim(-2.4, 3.0)
ax.axis("off")
ax.set_title("农村寄递物流相关政策脉络（2014—2026年）", fontsize=12.5, fontweight="bold", pad=6)
save(fig, "图2_农村寄递物流政策脉络.png")

# ---------- 图5 “两条线”教学设计路线图 ----------
stages = ["情境导入", "任务一\n拆账", "任务二\n算账", "任务三\n决策", "总结升华"]
pro = ["真实案例感知：\n千年贡桃为何出村难", "成本性态分类\n混合成本分解\n单位成本计算", "本量利分析\n保本点计算\n降本路径比较", "数据真实与\n经营决策\n（角色扮演）", "方法归纳\n一分钟反思"]
siz = ["文化素养·职业精神：\n地域文化自信、田间地头的敬业", "政治认同：\n从成本规律理解国家政策", "家国情怀：\n“半城郊型”经济一脉相承", "法治·道德·社会责任：\n三坚三守、人民邮政为人民", "价值内化：\n从“知”到“信”再到“行”"]
fig, ax = plt.subplots(figsize=(12.2, 4.8))
ax.set_xlim(0, 10); ax.set_ylim(0, 4.8); ax.axis("off")
ax.text(0.15, 4.45, "专业知识线", fontsize=11.5, fontweight="bold", color=BLUE, ha="left")
ax.text(0.15, 0.15, "课程思政线", fontsize=11.5, fontweight="bold", color=ORANGE, ha="left")
w, gap = 1.72, 0.22
for i, (s, p_, z) in enumerate(zip(stages, pro, siz)):
    x0 = 0.35 + i * (w + gap)
    ax.add_patch(plt.Rectangle((x0, 2.95), w, 1.15, fc="#EAF1FB", ec=BLUE, lw=1.3))
    ax.text(x0 + w / 2, 3.82, s, ha="center", va="center", fontsize=10.5, fontweight="bold", color=BLUE)
    ax.text(x0 + w / 2, 3.30, p_, ha="center", va="center", fontsize=8.3, color="#333333")
    ax.add_patch(plt.Rectangle((x0, 0.55), w, 1.15, fc="#FDF0E6", ec=ORANGE, lw=1.3))
    ax.text(x0 + w / 2, 1.12, z, ha="center", va="center", fontsize=8.3, color="#333333")
    ax.annotate("", xy=(x0 + w / 2, 2.95), xytext=(x0 + w / 2, 1.70), arrowprops=dict(arrowstyle="<->", color=GRAY, lw=1.1))
    if i < len(stages) - 1:
        ax.annotate("", xy=(x0 + w + gap - 0.02, 3.52), xytext=(x0 + w + 0.02, 3.52), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.4))
        ax.annotate("", xy=(x0 + w + gap - 0.02, 1.12), xytext=(x0 + w + 0.02, 1.12), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.4))
ax.text(5.0, 2.33, "同一环节同步推进 · 思政元素由知识分析中自然生成", ha="center", va="center", fontsize=9.2, color=GRAY, style="italic")
ax.set_title("“两条线”同步推进的教学设计路线", fontsize=12.5, fontweight="bold", pad=4)
save(fig, "图7_两条线教学设计路线图.png")
