# 问题1工作空间 - 专用指导

## 你的任务
专注处理问题1的完整建模流程：题目分析→模型建立→算法实现→结果验证

## 工作目录
- **代码文件**: `code/problem_01.py`
- **数据文件**: `data/附件1.xlsx`
- **结果目录**: `results/`

## 重要约束

### ✅ 可以做的
- 修改本工作空间内的任何文件
- 使用 `shared/common_tools/` 中的通用工具
- 在 `results/` 目录中保存任何结果

### ❌ 不可以做的
- 访问或修改其他工作空间的文件
- 修改主项目 `code/` 目录中的文件

## 结果输出规范
- **图表**: `results/figures/fig_描述.png` (PNG, 300dpi)
- **数据表**: `results/tables/table_描述.csv` (CSV, UTF-8)
- **报告**: `results/report.md` (Markdown)

## 工作流程
1. 题目分析：理解问题要求和附件数据
2. 模型建立：在 `code/problem_01.py` 中编写模型代码
3. 算法实现：实现求解算法，处理数据和参数
4. 结果验证：运行代码生成结果，检查合理性
5. 完成任务：确保结果保存到 `results/` 目录

## 参考资源

### 共享工具库（推荐使用）
工作区提供了完整的共享工具库，大幅提升开发效率：

**数据处理工具** (`data_processing.py`):
```python
import sys
sys.path.append('../../../shared/common_tools')
from data_processing import DataProcessor

processor = DataProcessor()
df = processor.load_data('data/附件1.xlsx')
df_clean = processor.clean_data(df, handle_missing='auto', remove_outliers=True)
df_norm = processor.normalize_data(df_clean, method='minmax')
```

**可视化工具** (`visualization.py`):
```python
from visualization import VisualizationTools

viz = VisualizationTools()
# 自动生成报告所需的所有图表
viz.create_report_figures(df_clean, 'results/figures')
# 绘制特定图表
fig = viz.plot_line_chart(x_data, y_data, title='趋势分析')
viz.save_figure(fig, 'results/figures/trend.png')
```

**模型评估工具** (`model_evaluation.py`):
```python
from model_evaluation import ModelEvaluator

evaluator = ModelEvaluator()
# 计算评估指标
metrics = evaluator.calculate_metrics(y_true, y_pred, task_type='regression')
# 生成详细报告
report = evaluator.generate_evaluation_report(y_true, y_pred, model_name='问题1模型')
evaluator.save_evaluation_report(report, 'results/report.md')
```

**文件操作工具** (`file_operations.py`):
```python
from file_operations import FileOperations

file_ops = FileOperations()
# 智能保存结果
file_ops.save_results(results_df, 'results/tables/final_results.csv')
# 备份重要文件
backup_path = file_ops.backup_file('code/problem_01.py')
```

### 项目资源
- **协作文档**: `../../docs/CLAUDE.md`
- **技术规范**: `../../CLAUDE.md`
- **项目计划**: `../../docs/PLAN.md`

## 完成检查清单
- [ ] 代码可以正常运行
- [ ] 所有结果保存到 `results/` 目录
- [ ] 图表和数据表格式正确
- [ ] 有完整的结果报告
- [ ] 结果经过充分验证

---

**工作空间ID**: workspace_problem_01 | **状态**: 已完成