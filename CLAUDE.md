# 数学建模工作区 - 技术规范

## 🎯 项目概述
- **用途**: 国赛数学建模多窗口并行协作
- **版本**: v1.0.0
- **核心**: 4个工作空间并行处理4个问题
- **目标**: 避免单对话混乱，提高效率

## 🛠️ 技术栈
- **Python**: 3.8+
- **核心库**: numpy, scipy, pandas, matplotlib, openpyxl, pyyaml
- **编码**: UTF-8
- **配置**: YAML

## 📁 核心目录结构
```
D:\Ap\Modex_on\
├── scripts/                # 工具脚本
├── templates/              # 项目模板
├── projects/               # 项目目录
├── shared/                 # 共享资源
└── README.md

项目结构：
项目名/
├── code/                   # 代码
├── data/                   # 数据
├── docs/                   # 文档
├── results/                # 结果
├── workspaces/             # 工作空间
└── project_config.yaml     # 项目配置
```

## 📋 代码规范

### 基本格式
```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def function_name(param: type) -> return_type:
    """函数说明"""
    # 实现
    return result

if __name__ == "__main__":
    # 主程序
    pass
```

### 命名规范
- 常量: `MAX_VALUE`
- 变量/函数: `variable_name`
- 类: `ClassName`
- 私有: `_private_var`

### 导入顺序
```python
# 1. 标准库
import os
import sys

# 2. 第三方库
import numpy as np
import pandas as pd

# 3. 共享工具库
import sys
sys.path.append('../../shared/common_tools')
from data_processing import DataProcessor
from visualization import VisualizationTools
from model_evaluation import ModelEvaluator
from file_operations import FileOperations

# 4. 本地模块
from utils import helper_function
```

## 🔄 标准工作流程

### 1. 创建项目
```bash
python scripts/create_project.py --competition 国赛 --year 2025 --problem A --problems 4
cd projects/2025_国赛_A题
```

### 2. 初始化工作空间
```bash
python ../../scripts/init_workspaces.py .
```

### 3. 多窗口协作
```bash
cd workspaces/workspace_problem_0X
```

### 4. 整合结果
```bash
python ../../scripts/merge_results.py .
```

## 🚫 协作规则

### ✅ 允许操作
- 修改本工作空间内的所有文件
- 使用 `shared/common_tools/` 中的工具
- 保存结果到本工作空间的 `results/` 目录

### ❌ 禁止操作
- 访问其他工作空间的文件
- 修改 `shared/` 目录中的文件
- 跳过结果整合直接提交

## 📊 结果输出规范

### 图表格式
```python
plt.savefig('results/figures/fig_name.png', dpi=300, bbox_inches='tight')
```

### 数据表格式
```python
df.to_csv('results/tables/table_name.csv', index=False, encoding='utf-8')
```

### 报告格式
```python
with open('results/report.md', 'w', encoding='utf-8') as f:
    f.write('# 结果报告\n')
```

## 🔧 常用命令

### 共享工具库使用
```python
# 添加共享工具路径
import sys
sys.path.append('../../shared/common_tools')

# 导入工具类
from data_processing import DataProcessor
from visualization import VisualizationTools
from model_evaluation import ModelEvaluator
from file_operations import FileOperations

# 标准化使用流程
processor = DataProcessor()
viz = VisualizationTools()
evaluator = ModelEvaluator()
file_ops = FileOperations()

# 数据处理
df = processor.load_data('data.xlsx')
df_clean = processor.clean_data(df, handle_missing='auto')

# 可视化
viz.create_report_figures(df_clean, 'results/figures')

# 模型评估
metrics = evaluator.calculate_metrics(y_true, y_pred, task_type='regression')
report = evaluator.generate_evaluation_report(y_true, y_pred, model_name='MyModel')

# 文件操作
file_ops.save_results(metrics, 'results/metrics.json')
file_ops.save_evaluation_report(report, 'results/report.md')
```

### 项目管理
```bash
# 创建项目
python scripts/create_project.py --competition 国赛 --year 2025 --problem A --problems 4

# 初始化工作空间
python scripts/init_workspaces.py .

# 状态管理
python scripts/status_manager.py              # 检查项目状态
python scripts/status_manager.py --auto-fix    # 自动修复状态问题
python scripts/status_manager.py --report      # 生成状态报告
python scripts/status_manager.py --progress    # 查看项目进度

# 整合结果
python scripts/merge_results.py .

# 清理项目
python scripts/cleanup_project.py . --force
```

### Python开发
```bash
# 安装依赖
pip install numpy scipy pandas matplotlib openpyxl pyyaml

# 运行代码
python code/problem_01.py

# 检查语法
python -m py_compile code/problem_01.py

# 脚本帮助
python scripts/create_project.py --help
```

## 🚨 常见问题解决

### 编码问题
```python
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
```

### 缺少依赖
```bash
pip install numpy scipy pandas matplotlib openpyxl pyyaml
```

### 文件路径问题
```python
import os
filepath = os.path.join('data', '附件1.xlsx')
```

### 项目创建失败
```bash
python --version
pip install numpy scipy pandas matplotlib openpyxl pyyaml
python scripts/create_project.py --competition 国赛 --year 2025 --problem A --problems 4
```

### 工作空间初始化失败
```bash
cat project_config.yaml
python ../../scripts/init_workspaces.py .
```

### 结果整合失败
```bash
ls workspaces/workspace_problem_01/results/
python ../../scripts/merge_results.py .
```

### 内存不足
```python
# 分块处理
for chunk in pd.read_csv('large_file.csv', chunksize=1000):
    process_chunk(chunk)

# 使用适当数据类型
df = pd.read_csv('data.csv', dtype={'column': 'float32'})
```

## 🔄 状态管理最佳实践

### 状态检查时机
- **项目初始化后**: 确保配置和状态正确
- **工作阶段结束时**: 验证进度和状态一致性
- **发现异常时**: 及时诊断和修复状态问题
- **准备提交前**: 确保所有状态准确无误

### 状态问题类型
```bash
# 运行状态检查，发现的问题类型：
1. 项目状态异常 - 如"cleaned"状态不正确
2. 问题状态不一致 - 配置状态与实际进度不符
3. 工作空间缺失 - 工作空间目录不存在
4. 数据文件缺失 - 配置的数据文件不存在
5. 代码文件缺失 - 预期的代码文件不存在
```

### 标准状态管理流程
```bash
# 1. 定期检查状态
python ../../scripts/status_manager.py

# 2. 发现问题时自动修复
python ../../scripts/status_manager.py --auto-fix

# 3. 生成详细报告了解情况
python ../../scripts/status_manager.py --report

# 4. 验证修复效果
python ../../scripts/status_manager.py --progress
```

### 状态数据文件
```bash
# 状态历史记录
.status.json           # 包含检查历史、问题记录、修复历史

# 状态报告
status_report.md       # 详细的项目状态分析报告
```

### 状态同步原则
1. **及时更新**: 工作进展后及时更新问题状态
2. **定期检查**: 定期运行状态检查确保一致性
3. **自动修复**: 遇到状态问题时优先使用自动修复
4. **历史追踪**: 保留状态历史，便于回溯和分析

## 📚 质量检查清单

### 代码质量
- [ ] 代码可以正常运行，无语法错误
- [ ] 遵循命名规范
- [ ] 有必要的注释
- [ ] 函数功能单一明确
- [ ] 避免代码重复

### 结果质量
- [ ] 结果保存到 `results/` 目录
- [ ] 图表格式正确（PNG, 300dpi）
- [ ] 数据表格式正确（CSV, UTF-8）
- [ ] 有完整的结果报告
- [ ] 结果经过验证

## 🛡️ 安全和稳定性

### 文件操作安全
```python
import os
if os.path.exists(filepath):
    data = pd.read_csv(filepath)
else:
    raise FileNotFoundError(f"文件不存在: {filepath}")

with open('results/data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
```

### 错误处理规范
```python
try:
    result = risky_operation()
except ValueError as e:
    print(f"数值错误: {e}")
except FileNotFoundError as e:
    print(f"文件未找到: {e}")
except Exception as e:
    print(f"未知错误: {e}")
```

### 输入验证
```python
def process_data(data, threshold):
    if not isinstance(data, pd.DataFrame):
        raise TypeError("data必须是pandas.DataFrame")
    if not 0 <= threshold <= 1:
        raise ValueError("threshold必须在0到1之间")
    # 处理逻辑
```

## 🔍 调试技巧

### 调试方法
```python
# 打印调试
print(f"当前值: {variable}, 类型: {type(variable)}")

# 断言检查
assert len(data) > 0, "数据不能为空"
assert all(data > 0), "所有值必须为正数"
```

### 性能优化
```python
# 向量化操作
result = data * 2

# 及时清理内存
del large_dataframe
import gc
gc.collect()
```

## 📖 参考资源

### 工作区文档
- **README.md** - 工作区概述和快速开始
- **1.md** - 详细架构设计（开发参考）

### 外部资源
- Python文档: https://docs.python.org/3/
- NumPy文档: https://numpy.org/doc/
- Pandas文档: https://pandas.pydata.org/docs/

### 脚本说明
- **scripts/README.md** - 工具脚本使用说明

## 🎯 最佳实践

### 开发效率提升
1. 复用共享工具
2. 模块化设计
3. 增量开发
4. 定期备份

### 代码质量保证
1. 代码审查
2. 单元测试
3. 文档更新
4. 性能优化

### 团队协作技巧
1. 明确分工
2. 定期同步
3. 及时沟通
4. 文档共享

---

**版本**: v1.0.0 | **更新**: 2026-05-20 | **重要性**: 必读文档