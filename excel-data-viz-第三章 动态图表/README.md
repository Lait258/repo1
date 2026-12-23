# Excel 数据可视化 · 第三章 动态图表 Python 复现

复现《Excel数据可视化——从图表到数据大屏》第三章的全部动态图表。
数据源为原书配套 Excel（见 `data/`），使用 Matplotlib / Pandas 实现。

## 目录结构

```
excel-data-viz-chapter3/
├── data/
│   └── 第三章 动态图表.xlsm        # 原书配套数据（含动态控件与公式）
├── scripts/
│   └── chapter3_dynamic_charts.py  # 全部图表复现脚本
├── figures/                        # 输出 PNG（7 张）
├── requirements.txt
├── .gitignore
└── README.md
```

## 运行

```bash
pip install -r requirements.txt
python scripts/chapter3_dynamic_charts.py
```

脚本内数据/输出路径基于仓库绝对路径，在仓库根目录（或任意目录）执行均可。

## 图表清单与实现要点

> 说明：原工作簿中的「动态图表」依赖下拉框 / 复选框 / 切片器等 Excel 控件交互，
> matplotlib 无法还原交互，本脚本按控件**默认选中状态**静态绘制当前显示的图表效果。

| 编号 | 图表 | 控件默认状态 | 实现要点 |
|---|---|---|---|
| 01 | 动态柱形图 | 月份=5月 | 分月数据 INDEX/VLOOKUP 动态取值，静态取第 5 个月 |
| 02 | 动态跑道图 | 月份=4月 | 对称轴 + 双向圆角横条（跑道式） |
| 03 | 动态南丁格尔圆环图 | 周期=近7天 | 极坐标 `bar` 玫瑰图加内半径 |
| 04 | 动态组合图 | 复选框全选 | 簇状柱形 + 次坐标折线（利润率） |
| 05 | 透视表切片器 | 学历维度 | 各学历平均月收入柱形图 + 均值线 |
| 06 | VBA动态玉玦图 | 周期=近30天 | 极坐标分段环形条（留缝） |
| 07 | 动态滑珠图 | 月份=1月 | 轨道 + 圆珠定位 |

## 环境要求

- Python 3.9+
- 见 `requirements.txt`
