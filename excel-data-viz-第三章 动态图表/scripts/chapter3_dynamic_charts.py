# -*- coding: utf-8 -*-
"""
《Excel数据可视化——从图表到数据大屏》第三章 动态图表 Python 复现
数据源: data/第三章 动态图表.xlsm
输出  : figures/ 下的 PNG 图片
依赖  : matplotlib, pandas, numpy, openpyxl

说明：动态图表在 Excel 中依赖下拉框/复选框/切片器等控件交互，
      本脚本按控件「默认选中状态」静态绘制当前显示的图表效果。
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DengXian"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.dpi"] = 100

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data", "第三章 动态图表.xlsm")
FIG = os.path.join(BASE, "figures")
os.makedirs(FIG, exist_ok=True)


def save(fig, name):
    fig.savefig(os.path.join(FIG, f"{name}.png"), bbox_inches="tight", dpi=150)
    plt.close(fig)
    print("saved:", name)


# ============ 1 动态柱形图（默认选中第5个月 = 5月）============
def chart01():
    months = ["1月", "2月", "3月", "4月", "5月", "6月"]
    regions = ["华北", "华南", "东北", "西北", "西南", "华东"]
    data = np.array([
        [259, 247, 705, 513, 463, 384],
        [235, 266, 529, 324, 579, 282],
        [330, 342, 705, 540, 492, 308],
        [282, 342, 599, 270, 492, 384],
        [282, 323, 705, 486, 405, 308],
        [965, 380, 282, 567, 463, 897],
    ])
    idx = 4
    vals = data[idx]
    fig, ax = plt.subplots(figsize=(8, 5))
    colors = ["#457B9D", "#6FB3B8", "#A8DADC", "#2A9D8F", "#F4A261", "#E76F51"]
    bars = ax.bar(regions, vals, width=0.55, color=colors)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width()/2, v + 15, int(v), ha="center", fontsize=10)
    ax.set_title(f"01 动态柱形图（当前：{months[idx]}）", fontsize=13)
    ax.set_ylabel("销量")
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "01_动态柱形图")


# ============ 2 动态跑道图（默认选中 4月）============
def chart02():
    depts = ["人力部", "行政部", "财务部", "工程部", "采购部", "销售部"]
    months = ["1月", "2月", "3月", "4月"]
    data = np.array([
        [130, 138, 130, 129],
        [226, 206, 217, 226],
        [238, 228, 255, 226],
        [293, 305, 314, 264],
        [326, 349, 316, 359],
        [451, 456, 406, 433],
    ])
    idx = 3
    vals = data[:, idx]
    fig, ax = plt.subplots(figsize=(9, 5))
    colors = plt.cm.viridis(np.linspace(0.15, 0.85, len(depts)))
    for i, (d, n) in enumerate(zip(depts, vals)):
        mid = vals.sum() * 0.5
        ax.barh(i, mid - n, left=n, color="#E9ECEF", height=0.62, zorder=1)
        ax.barh(i, n, color=colors[i], height=0.62, zorder=2)
        ax.text(mid + 10, i, f"{int(n)} 人", va="center", fontsize=10)
    ax.set_yticks(range(len(depts)))
    ax.set_yticklabels(depts)
    ax.axvline(vals.sum()*0.5, color="#CED4DA", lw=0.8, ls="--")
    ax.set_xlim(0, vals.sum()*0.5 + vals.sum()*0.12)
    ax.set_title(f"02 动态跑道图（当前：{months[idx]}）", fontsize=13)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "02_动态跑道图")


# ============ 3 动态南丁格尔圆环图（默认 近7天）============
def chart03():
    sources = ["首页推荐", "关注页面", "搜索", "个人主页", "其他来源"]
    vals = np.array([0.44, 0.17, 0.15, 0.08, 0.16])
    fig, ax = plt.subplots(figsize=(7, 7), subplot_kw=dict(projection="polar"))
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)
    n = len(vals)
    theta = 2*np.pi/n
    inner = vals.min() * 0.45
    colors = ["#2A9D8F", "#6FB3B8", "#A8DADC", "#457B9D", "#F4A261"]
    for i, v in enumerate(vals):
        ax.bar(i*theta, v-inner, bottom=inner, width=theta*0.9,
               color=colors[i], edgecolor="white", lw=2)
        ang = i*theta + theta/2
        ax.text(ang, v + 0.05, f"{sources[i]}\n{v:.0%}",
                ha="center", va="center", fontsize=9)
    ax.set_ylim(0, vals.max()*1.2)
    ax.set_xticks([]); ax.set_yticks([])
    ax.spines["polar"].set_visible(False)
    ax.set_title("03 动态南丁格尔圆环图（近7天 流量来源占比）", pad=20)
    save(fig, "03_动态南丁格尔圆环图")


# ============ 4 动态组合图（复选框默认全选）============
def chart04():
    cats = ["口红", "面膜", "隔离", "粉底液"]
    sales = [2800, 2564, 2282, 2353]
    profit = [1896, 1563, 986, 1324]
    margin = [p/s for p, s in zip(profit, sales)]
    x = np.arange(len(cats))
    w = 0.32
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(x - w/2, sales, w, color="#A8DADC", label="销售额", zorder=2)
    ax.bar(x + w/2, profit, w, color="#6FB3B8", label="利润", zorder=2)
    for i, s in enumerate(sales):
        ax.text(i - w/2, s + 40, int(s), ha="center", fontsize=9)
    for i, p in enumerate(profit):
        ax.text(i + w/2, p + 40, int(p), ha="center", fontsize=9)
    ax2 = ax.twinx()
    ax2.plot(x, margin, color="#E76F51", marker="o", lw=2, label="利润率")
    for i, m in enumerate(margin):
        ax2.text(i, m + 0.02, f"{m:.1%}", ha="center", fontsize=9, color="#E76F51")
    ax.set_xticks(x); ax.set_xticklabels(cats)
    ax.set_ylabel("金额（元）")
    ax2.set_ylabel("利润率")
    ax.set_title("04 动态组合图（2022年化妆品销售情况）")
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1+h2, l1+l2, loc="upper right", fontsize=9)
    ax.spines[["top"]].set_visible(False)
    save(fig, "04_动态组合图")


# ============ 5 透视表切片器（学历 → 月收入均值）============
def chart05():
    edu = ["本科", "博士", "高中", "硕士", "专科"]
    avg = [6138.32, 7187.0, 5853.63, 6739.01, 6908.04]
    fig, ax = plt.subplots(figsize=(8, 5))
    colors = ["#457B9D"] * len(edu)
    bars = ax.bar(edu, avg, width=0.55, color=colors)
    bars[1].set_color("#E76F51")
    for b, v in zip(bars, avg):
        ax.text(b.get_x() + b.get_width()/2, v + 40, f"{v:,.0f}", ha="center", fontsize=9)
    ax.axhline(np.mean(avg), color="#2A9D8F", ls="--", lw=1.2)
    ax.text(len(edu)-0.4, np.mean(avg), f"均值 {np.mean(avg):,.0f}",
            color="#2A9D8F", va="bottom", ha="right", fontsize=9)
    ax.set_title("05 透视表切片器（各学历平均月收入）")
    ax.set_ylabel("平均月收入（元）")
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "05_透视表切片器")


# ============ 6 VBA动态玉玦图（默认 近30天）============
def chart06():
    sources = ["个人主页", "搜索", "关注页面", "首页推荐"]
    vals = np.array([0.09, 0.24, 0.29, 0.38])
    fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(projection="polar"))
    ax.set_theta_zero_location("N"); ax.set_theta_direction(-1)
    colors = ["#2A9D8F", "#6FB3B8", "#A8DADC", "#F4A261"]
    bottom = 0
    for i, v in enumerate(vals):
        ang = v * 2*np.pi
        ax.barh(1, ang, left=bottom, height=0.5, color=colors[i],
                edgecolor="white", lw=2)
        mid = bottom + ang/2
        ax.text(mid, 1.02, f"{sources[i]} {v:.0%}",
                ha="center", va="center", fontsize=9)
        bottom += ang
    ax.set_ylim(0, 1.6); ax.set_yticks([]); ax.set_xticks([])
    ax.spines["polar"].set_visible(False)
    ax.set_title("06 VBA动态玉玦图（近30天 流量来源占比）", pad=20)
    save(fig, "06_VBA动态玉玦图")


# ============ 7 动态滑珠图（默认 选项1/组合框1 = 1月）============
def chart07():
    regions = ["华北", "华南", "东北", "西北", "西南", "华东"]
    complete = [0.32, 0.49, 0.65, 0.73, 0.536, 0.32]
    fig, ax = plt.subplots(figsize=(8, 5))
    for i, r in enumerate(regions):
        ax.plot([0, 1], [i, i], color="#DEE2E6", lw=7,
                solid_capstyle="round", zorder=1)
        ax.plot([0, complete[i]], [i, i], color="#2A9D8F", lw=7,
                solid_capstyle="round", zorder=2)
        ax.plot(complete[i], i, "o", ms=15, color="#1B5E20", zorder=3)
        ax.plot(complete[i], i, "o", ms=7, color="white", zorder=4)
        ax.text(complete[i], i+0.22, f"{complete[i]:.0%}", ha="center", fontsize=9)
    ax.set_yticks(range(len(regions)))
    ax.set_yticklabels(regions)
    ax.set_xlim(-0.05, 1.1)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.xaxis.set_major_formatter(lambda v, p: f"{v:.0%}")
    ax.set_title("07 动态滑珠图（1月 各区域完成率）")
    ax.spines[["top", "right", "left"]].set_visible(False)
    save(fig, "07_动态滑珠图")


if __name__ == "__main__":
    chart01(); chart02(); chart03(); chart04()
    chart05(); chart06(); chart07()
    print("第三章全部图表生成完毕")
