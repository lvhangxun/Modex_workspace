# 通用工具库

## 概述
提供数学建模常用的数据处理、可视化、模型评估和文件操作等核心工具函数。

## 工具模块

### 📊 data_processing.py - 数据处理工具
**主要功能**:
- `DataProcessor.load_data()`: 智能数据加载，支持CSV/Excel/JSON/TXT等多种格式
- `DataProcessor.clean_data()`: 全方位数据清洗，去重、缺失值处理、异常值检测
- `DataProcessor.normalize_data()`: 数据标准化，支持Min-Max、Z-Score、鲁棒标准化
- `DataProcessor.handle_missing_values()`: 灵活的缺失值处理策略
- `DataProcessor.convert_data_types()`: 数据类型转换和优化
- `DataProcessor.feature_engineering()`: 特征工程，支持多项式、交互、对数等特征
- `DataProcessor.split_data()`: 智能数据分割
- `DataProcessor.get_data_info()`: 全面的数据信息分析

**使用示例**:
```python
from data_processing import DataProcessor

processor = DataProcessor()
# 加载数据
df = processor.load_data('data.xlsx')
# 数据清洗
df_clean = processor.clean_data(df, handle_missing='auto', remove_outliers=True)
# 数据标准化
df_norm = processor.normalize_data(df_clean, method='minmax')
```

### 📈 visualization.py - 可视化工具
**主要功能**:
- `VisualizationTools.plot_line_chart()`: 折线图，支持趋势线
- `VisualizationTools.plot_scatter()`: 散点图，支持趋势线添加
- `VisualizationTools.plot_bar_chart()`: 柱状图，支持水平/垂直方向
- `VisualizationTools.plot_heatmap()`: 热力图，支持相关性矩阵
- `VisualizationTools.plot_histogram()`: 直方图，展示数据分布
- `VisualizationTools.plot_box_plot()`: 箱线图，异常值检测
- `VisualizationTools.plot_pie_chart()`: 饼图，比例展示
- `VisualizationTools.plot_correlation_matrix()`: 相关性矩阵
- `VisualizationTools.plot_time_series()`: 时间序列图
- `VisualizationTools.plot_subplots()`: 多子图组合
- `VisualizationTools.create_report_figures()`: 自动生成报告所需图表
- `VisualizationTools.save_figure()`: 高质量图表保存（300dpi）

**使用示例**:
```python
from visualization import VisualizationTools

viz = VisualizationTools(figsize=(12, 6))
# 绘制折线图
fig = viz.plot_line_chart(x_data, y_data, title='趋势图', save_path='results/trend.png')
# 生成报告图表
viz.create_report_figures(df, output_dir='results/figures')
```

### 🎯 model_evaluation.py - 模型评估工具
**主要功能**:
- `ModelEvaluator.calculate_metrics()`: 计算各类评估指标
- `ModelEvaluator.cross_validation()`: 交叉验证和模型稳定性评估
- `ModelEvaluator.feature_importance()`: 特征重要性分析
- `ModelEvaluator.residual_analysis()`: 残差分析和模型诊断
- `ModelEvaluator.model_comparison()`: 多模型对比分析
- `ModelEvaluator.classification_report_detailed()`: 详细分类报告
- `ModelEvaluator.regression_report_detailed()`: 详细回归报告
- `ModelEvaluator.generate_evaluation_report()`: 自动生成评估报告

**支持指标**:
- **回归**: MSE, RMSE, MAE, R², MAPE
- **分类**: 准确率、精确率、召回率、F1分数

**使用示例**:
```python
from model_evaluation import ModelEvaluator

evaluator = ModelEvaluator()
# 计算指标
metrics = evaluator.calculate_metrics(y_true, y_pred, task_type='regression')
# 交叉验证
cv_results = evaluator.cross_validation(model, X, y, cv=5)
# 生成报告
report = evaluator.generate_evaluation_report(y_true, y_pred, model_name='MyModel')
evaluator.save_evaluation_report(report, 'results/evaluation_report.md')
```

### 📁 file_operations.py - 文件操作工具
**主要功能**:
- `FileOperations.save_results()`: 智能文件保存，支持多种格式
- `FileOperations.load_results()`: 智能文件加载
- `FileOperations.create_directory()`: 目录创建
- `FileOperations.backup_file()`: 文件备份，带时间戳
- `FileOperations.get_file_info()`: 获取详细文件信息
- `FileOperations.list_files()`: 文件列表和搜索
- `FileOperations.copy_files()`: 批量文件复制
- `FileOperations.move_files()`: 批量文件移动
- `FileOperations.delete_files()`: 安全文件删除
- `FileOperations.clean_directory()`: 目录清理
- `FileOperations.get_operation_log()`: 操作日志记录

**支持格式**: CSV, Excel, JSON, Pickle, TXT

**使用示例**:
```python
from file_operations import FileOperations

file_ops = FileOperations()
# 保存结果
file_ops.save_results(df, 'results/data.csv', format='csv')
# 备份文件
backup_path = file_ops.backup_file('important_data.xlsx')
# 获取文件信息
info = file_ops.get_file_info('data.csv')
```

## 使用方法

### 基础使用
```python
import sys
sys.path.append('D:/Ap/Modex_on/shared/common_tools')

# 导入工具类
from data_processing import DataProcessor
from visualization import VisualizationTools
from model_evaluation import ModelEvaluator
from file_operations import FileOperations
```

### 在工作空间中使用
```python
# 添加共享工具路径
import sys
sys.path.append('../../../shared/common_tools')

from data_processing import load_data, clean_data
from visualization import plot_results, save_figure
from model_evaluation import calculate_metrics
```

### 完整工作流程示例
```python
# 1. 数据处理
from data_processing import DataProcessor
processor = DataProcessor()
df = processor.load_data('data.xlsx')
df_clean = processor.clean_data(df)

# 2. 数据可视化
from visualization import VisualizationTools
viz = VisualizationTools()
viz.create_report_figures(df_clean, 'results/figures')

# 3. 模型评估
from model_evaluation import ModelEvaluator
evaluator = ModelEvaluator()
metrics = evaluator.calculate_metrics(y_true, y_pred)
report = evaluator.generate_evaluation_report(y_true, y_pred)

# 4. 结果保存
from file_operations import FileOperations
file_ops = FileOperations()
file_ops.save_results(metrics, 'results/metrics.json')
file_ops.save_evaluation_report(report, 'results/report.md')
```

## 依赖安装
```bash
# 核心依赖
pip install numpy pandas matplotlib scipy openpyxl

# 可选依赖（用于高级功能）
pip install scikit-learn seaborn
```

## 特性优势

### 🚀 高效便捷
- 一行代码完成复杂数据处理
- 智能格式检测和转换
- 自动化报告生成

### 📊 功能全面
- 覆盖数据处理的完整流程
- 支持多种可视化和评估方法
- 完善的文件操作管理

### 🛡️ 安全可靠
- 全面的错误处理
- 自动备份机制
- 操作日志记录

### 🎯 专业规范
- 符合数学建模规范
- 高质量图表输出（300dpi）
- 标准化评估指标

## 版本信息
- **版本**: v2.0.0
- **更新**: 2026-05-21
- **状态**: ✅ 已完善

## 测试验证
所有模块均包含内置测试代码，可直接运行验证：
```bash
python data_processing.py
python visualization.py
python model_evaluation.py
python file_operations.py
```

---

**维护者**: Claude Code | **用途**: 数学建模通用工具库