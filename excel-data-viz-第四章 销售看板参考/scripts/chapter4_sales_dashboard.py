# -*- coding: utf-8 -*-
"""
《Excel数据可视化——从图表到数据大屏》第四章 销售看板数据大屏 Python 复现
数据源: data/第四章 销售看板参考.xlsx
输出  : figures/ 下的 PNG 图片
依赖  : matplotlib, pandas, numpy, openpyxl

说明：原「数据大屏」工作表的图表全部悬浮于空白单元格之上，
      数据引用自「统计数据」「销售明细」「成本明细」三个表。
      本脚本从这三张源表读取/聚合数据后复现大屏各图表。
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
DATA = os.path.join(BASE, "data", "第四章 销售看板参考.xlsx")
FIG = os.path.join(BASE, "figures")
os.makedirs(FIG, exist_ok=True)

PALETTE = ["#2A9D8F", "#6FB3B8", "#A8DADC", "#457B9D", "#F4A261", "#E76F51", "#E9C46A"]


def save(fig, name):
    fig.savefig(os.path.join(FIG, f"{name}.png"), bbox_inches="tight", dpi=150)
    plt.close(fig)
    print("saved:", name)


def load_detail():
    return pd.read_excel(DATA, sheet_name="销售明细")


# 产品类别销售额占比环形图
def sale_product_cat(detail):
    cats = detail.groupby("产品类别")["订单额"].sum()
    cats = cats.reindex(["办公用品", "家具产品", "数码电子"]).dropna()
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(cats.values, labels=cats.index, autopct="%.1f%%", startangle=90,
           counterclock=False, colors=PALETTE,
           wedgeprops=dict(width=0.4, edgecolor="white"))
    ax.set_title("产品类别销售额占比", fontsize=14)
    save(fig, "Sales_01_产品类别销量环形图")


# 各月销售额面积图
def sale_month_sales(detail):
    order = [f"{i}月" for i in range(1, 13)]
    sale = detail.groupby("月份_销售")["订单额"].sum()
    vals = [float(sale.get(m, 0))/10000 for m in order]
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.fill_between(range(12), vals, color="#6FB3B8", alpha=0.4)
    ax.plot(range(12), vals, color="#2A9D8F", lw=2, marker="o", ms=5)
    for i, v in enumerate(vals):
        ax.text(i, v + 2, f"{v:.0f}", ha="center", fontsize=8)
    ax.set_xticks(range(12)); ax.set_xticklabels(order, fontsize=9)
    ax.set_title("各月销售额（万元）", fontsize=14)
    ax.set_ylabel("销售额（万）")
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "Sales_02_各月销售额面积图")


# 区域销量柱形图
def sale_region(detail):
    qty = detail.groupby("区域")["订单额"].count()
    fig, ax = plt.subplots(figsize=(8, 5))
    colors = PALETTE[:len(qty)]
    bars = ax.bar(qty.index, qty.values, width=0.55, color=colors)
    for b, v in zip(bars, qty.values):
        ax.text(b.get_x() + b.get_width()/2, v + 3, str(int(v)), ha="center", fontsize=10)
    ax.set_title("各区域销量", fontsize=14)
    ax.set_ylabel("销量")
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "Sales_03_区域销量柱形图")


# 快递公司销量柱形图
def sale_express(detail):
    qty = detail.groupby("快递公司")["订单额"].count()
    fig, ax = plt.subplots(figsize=(8, 5))
    colors = PALETTE[:len(qty)]
    bars = ax.bar(qty.index, qty.values, width=0.55, color=colors)
    for b, v in zip(bars, qty.values):
        ax.text(b.get_x() + b.get_width()/2, v + 3, str(int(v)), ha="center", fontsize=10)
    ax.set_title("各快递公司销量", fontsize=14)
    ax.set_ylabel("销量")
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "Sales_04_快递公司销量柱形图")


# 商品销售额 Top3 堆叠条形图
def sale_top3(detail):
    top = detail.groupby("产品名称")["订单额"].sum().nlargest(3)
    qty = detail.groupby("产品名称")["订单额"].count().reindex(top.index)
    names = [n[:20] for n in top.index]
    fig, ax = plt.subplots(figsize=(9, 5))
    y = np.arange(len(top))
    ax.barh(y, qty.values, color="#6FB3B8", height=0.5)
    for i, (n, s) in enumerate(zip(names, top.values)):
        ax.text(qty.values[i] + 1, i, f"{n}  {s/10000:.2f}万",
                va="center", fontsize=9)
    ax.set_yticks(y); ax.set_yticklabels([""]*len(top))
    ax.invert_yaxis()
    ax.set_title("商品销售额 Top3", fontsize=14)
    ax.set_xlabel("销量（件）")
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "Sales_05_商品销售额Top3")


# 利润额占销售额比例环形图
def sale_profit_ratio(detail):
    total_sale = detail["订单额"].sum()
    total_profit = detail["利润额"].sum()
    ratio = total_profit / total_sale if total_sale else 0
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie([ratio, 1-ratio], colors=["#2A9D8F", "#E9ECEF"],
           startangle=90, counterclock=False, wedgeprops=dict(width=0.35))
    ax.text(0, 0, f"{ratio:.1%}", ha="center", va="center", fontsize=26, color="#2A9D8F")
    ax.set_title("利润额占销售额比例", fontsize=14)
    save(fig, "Sales_06_利润额占比环形图")


# 成本构成环形图
def sale_cost():
    cost = pd.read_excel(DATA, sheet_name="成本明细")
    agg = cost.groupby("类别")["成本"].sum()
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(agg.values, labels=agg.index, autopct="%.1f%%",
           startangle=90, counterclock=False, colors=PALETTE,
           wedgeprops=dict(width=0.4, edgecolor="white"))
    ax.set_title("成本构成", fontsize=14)
    save(fig, "Sales_07_成本构成环形图")


# KPI 指标卡片
def sale_kpi_cards(detail):
    total_sale = detail["订单额"].sum()
    total_qty = detail["订单额"].count()
    total_profit = detail["利润额"].sum()
    fig, axes = plt.subplots(1, 4, figsize=(14, 4))
    kpis = [
        ("总销售额(万)", f"{total_sale/10000:.1f}"),
        ("总订单量", f"{total_qty:,}"),
        ("总利润额(万)", f"{total_profit/10000:.1f}"),
        ("平均订单额(元)", f"{detail['订单额'].mean():.0f}"),
    ]
    for ax, (label, val) in zip(axes, kpis):
        ax.axis("off")
        ax.text(0.5, 0.6, val, ha="center", va="center", fontsize=24,
                color="#2A9D8F", fontweight="bold")
        ax.text(0.5, 0.25, label, ha="center", va="center", fontsize=11, color="#666")
    fig.suptitle("销售核心指标", fontsize=15, y=1.02)
    save(fig, "Sales_08_KPI指标卡")


# 各月订单量柱形图
def sale_month_qty(detail):
    order = [f"{i}月" for i in range(1, 13)]
    qty = detail.groupby("月份_销售")["订单额"].count()
    vals = [int(qty.get(m, 0)) for m in order]
    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(order, vals, width=0.55, color="#A8DADC")
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width()/2, v + 5, str(v), ha="center", fontsize=8)
    ax.set_title("各月订单量", fontsize=14)
    ax.set_ylabel("订单量")
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "Sales_09_各月订单量柱形图")


# 区域销售额柱形图
def sale_region_sale(detail):
    sale = detail.groupby("区域")["订单额"].sum()
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(sale.index, sale.values/10000, width=0.55, color=PALETTE[:len(sale)])
    for b, v in zip(bars, sale.values/10000):
        ax.text(b.get_x() + b.get_width()/2, v + 1, f"{v:.1f}", ha="center", fontsize=9)
    ax.set_title("各区域销售额（万元）", fontsize=14)
    ax.set_ylabel("销售额（万）")
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "Sales_10_区域销售额柱形图")


# 快递公司销售额柱形图
def sale_express_sale(detail):
    sale = detail.groupby("快递公司")["订单额"].sum()
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(sale.index, sale.values/10000, width=0.55, color=PALETTE[:len(sale)])
    for b, v in zip(bars, sale.values/10000):
        ax.text(b.get_x() + b.get_width()/2, v + 1, f"{v:.1f}", ha="center", fontsize=9)
    ax.set_title("各快递公司销售额（万元）", fontsize=14)
    ax.set_ylabel("销售额（万）")
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "Sales_11_快递公司销售额柱形图")


if __name__ == "__main__":
    detail = load_detail()
    sale_product_cat(detail)
    sale_month_sales(detail)
    sale_region(detail)
    sale_express(detail)
    sale_top3(detail)
    sale_profit_ratio(detail)
    sale_cost()
    sale_kpi_cards(detail)
    sale_month_qty(detail)
    sale_region_sale(detail)
    sale_express_sale(detail)
    print("销售看板数据大屏全部图表生成完毕")
