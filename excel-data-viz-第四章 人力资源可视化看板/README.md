# Excel 数据可视化 · 第四章 人力资源可视化看板 Python 复现

复现《Excel数据可视化——从图表到数据大屏》第四章的人力资源可视化看板。
数据源为原书配套 Excel（见 `data/`），使用 Matplotlib / Pandas 实现。

## 目录结构

```
excel-data-viz-hr-dashboard/
├── data/
│   └── 第四章 人力资源可视化看板.xlsx   # 原书配套数据（1470 条员工明细）
├── scripts/
│   └── chapter4_hr_dashboard.py         # 看板图表复现脚本
├── figures/                             # 输出 PNG（6 张）
├── requirements.txt
├── .gitignore
└── README.md
```

## 运行

```bash
pip install -r requirements.txt
python scripts/chapter4_hr_dashboard.py
```

脚本内数据/输出路径基于仓库绝对路径，在仓库根目录（或任意目录）执行均可。

## 图表清单与实现要点

> 说明：原工作簿把「员工明细数据 + 统计辅助区 + 6 张图表」放在同一个工作表内
> （图表悬浮在 O~W 列空白区域）。本脚本从辅助统计区读取聚合结果后独立成图。

| 编号 | 图表 | 数据 | 实现要点 |
|---|---|---|---|
| HR_01 | 年龄分布环形图 | 年龄段 → 人数 | `pie` + 环形宽度 |
| HR_02 | 性别分布环形图 | 男/女 → 人数 | 双色环形 |
| HR_03 | 婚姻状况环形图 | 单身/已婚/离异 → 人数 | 三色环形 |
| HR_04 | 学历条形图 | 学历 → 人数 | 横向 `barh` + 数值标签 |
| HR_05 | 部门条形图 | 部门 → 人数 | 横向 `barh` + 数值标签 |
| HR_06 | 入转调柱形图 | 入职/转入/转出 | `bar` 分色 |

## 环境要求

- Python 3.9+
- 见 `requirements.txt`
