# -*- coding: utf-8 -*-
"""
《Excel数据可视化——从图表到数据大屏》第四章 人力资源可视化看板 Python 复现
数据源: data/第四章 人力资源可视化看板.xlsx
输出  : figures/ 下的 PNG 图片
依赖  : matplotlib, pandas, numpy, openpyxl
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DengXian"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.dpi"] = 100

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data", "第四章 人力资源可视化看板.xlsx")
FIG = os.path.join(BASE, "figures")
os.makedirs(FIG, exist_ok=True)

PALETTE = ["#2A9D8F", "#6FB3B8", "#A8DADC", "#457B9D", "#F4A261", "#E76F51", "#E9C46A"]


def save(fig, name):
    fig.savefig(os.path.join(FIG, f"{name}.png"), bbox_inches="tight", dpi=150)
    plt.close(fig)
    print("saved:", name)


# 年龄分布环形图
def hr_age():
    ages = ["18-24", "25-29", "30-34", "35-39", "40=<"]
    vals = [97, 229, 325, 297, 522]
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(vals, labels=ages, autopct="%.1f%%", startangle=90,
           counterclock=False, colors=PALETTE,
           wedgeprops=dict(width=0.4, edgecolor="white"))
    ax.set_title("年龄分布", fontsize=14)
    save(fig, "HR_01_年龄环形图")


# 性别分布环形图
def hr_gender():
    labels = ["男", "女"]
    vals = [882, 588]
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(vals, labels=labels, autopct="%.1f%%", startangle=90,
           counterclock=False, colors=["#457B9D", "#F4A261"],
           wedgeprops=dict(width=0.4, edgecolor="white"))
    ax.set_title("性别分布", fontsize=14)
    save(fig, "HR_02_性别环形图")


# 婚姻状况环形图
def hr_marriage():
    labels = ["单身", "已婚", "离异"]
    vals = [470, 673, 327]
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(vals, labels=labels, autopct="%.1f%%", startangle=90,
           counterclock=False, colors=["#2A9D8F", "#6FB3B8", "#A8DADC"],
           wedgeprops=dict(width=0.4, edgecolor="white"))
    ax.set_title("婚姻状况", fontsize=14)
    save(fig, "HR_03_婚姻状况环形图")


# 学历条形图
def hr_edu():
    labels = ["专科以下", "专科", "本科", "硕士研究生", "博士研究生"]
    vals = [282, 170, 572, 398, 48]
    fig, ax = plt.subplots(figsize=(8, 5))
    y = np.arange(len(labels))
    bars = ax.barh(y, vals, color="#6FB3B8", height=0.55)
    for b, v in zip(bars, vals):
        ax.text(v + 8, b.get_y() + b.get_height()/2, str(v), va="center", fontsize=10)
    ax.set_yticks(y); ax.set_yticklabels(labels)
    ax.invert_yaxis()
    ax.set_title("学历分布", fontsize=14)
    ax.set_xlabel("人数")
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "HR_04_学历条形图")


# 部门条形图
def hr_dept():
    labels = ["销售部", "研发部", "信息技术部", "行政部", "人力资源部", "财务部"]
    vals = [437, 799, 162, 9, 46, 17]
    fig, ax = plt.subplots(figsize=(8, 5))
    y = np.arange(len(labels))
    bars = ax.barh(y, vals, color="#457B9D", height=0.55)
    for b, v in zip(bars, vals):
        ax.text(v + 8, b.get_y() + b.get_height()/2, str(v), va="center", fontsize=10)
    ax.set_yticks(y); ax.set_yticklabels(labels)
    ax.invert_yaxis()
    ax.set_title("部门人数分布", fontsize=14)
    ax.set_xlabel("人数")
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "HR_05_部门条形图")


# 入转调柱形图
def hr_move():
    labels = ["入职", "转入", "转出"]
    vals = [40, 5, 5]
    fig, ax = plt.subplots(figsize=(6, 5))
    colors = ["#2A9D8F", "#6FB3B8", "#E76F51"]
    bars = ax.bar(labels, vals, width=0.5, color=colors)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width()/2, v + 0.5, str(v), ha="center", fontsize=12)
    ax.set_title("本月入转调", fontsize=14)
    ax.set_ylabel("人数")
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "HR_06_入转调柱形图")


if __name__ == "__main__":
    hr_age(); hr_gender(); hr_marriage()
    hr_edu(); hr_dept(); hr_move()
    print("人力资源可视化看板全部图表生成完毕")
