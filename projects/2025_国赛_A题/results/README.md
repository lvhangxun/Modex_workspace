# 结果目录说明

## 目录结构
- `problem_01/`: 问题1的结果
- `problem_02/`: 问题2的结果
- `problem_03/`: 问题3的结果
- `problem_04/`: 问题4的结果
- `integrated/`: 整合后的结果

## 结果文件规范
每个问题的结果目录包含：
- `figures/`: 图表文件（PNG格式，300dpi）
- `tables/`: 数据表格（CSV格式，UTF-8编码）

## 文件命名规范
- 图表：`fig_描述.png` （如：fig1_model_result.png）
- 表格：`table_描述.csv` （如：table1_model_params.csv）
- 报告：`report.md`

## 结果整合
使用 `merge_results.py` 脚本自动整合各工作空间的结果。
