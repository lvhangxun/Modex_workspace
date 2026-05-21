# 数学建模多窗口并行工作区

## 🎯 工作区概述
专门为数学建模竞赛设计的多窗口并行工作区，支持4个Claude对话窗口同时协作，每个窗口专注处理一个问题，避免混乱，大幅提高效率。

## 🚀 5分钟快速开始

### 步骤1: 创建项目（2分钟）
```bash
python scripts/create_project.py --competition 国赛 --year 2025 --problem A --problems 4
```

### 步骤2: 初始化工作空间（1分钟）
```bash
cd projects/2025_国赛_A题
python ../../scripts/init_workspaces.py .
```

### 步骤3: 4个对话框协作（1分钟）
使用以下提示词分别启动4个Claude对话框：

**主管理者对话框**：
```
你现在是数学建模项目的主管理者，负责整体协调和整合。
工作目录：D:\Ap\Modex_on\projects\2025_国赛_A题
请先阅读.claude/rules.md了解具体职责。
```

**问题1-4专家对话框**：
```
你现在是数学建模大师，现在你专注完成问题1。
工作目录：D:\Ap\Modex_on\projects\2025_国赛_A题\workspaces\workspace_problem_0X
请先阅读CLAUDE.md和.claude/rules.md了解具体任务。
```

详细启动说明请查看：`QUICKSTART_4DIALOGUES.md`

### 步骤4: 整合结果（1分钟）
```bash
python ../../scripts/merge_results.py .
```

## 📁 核心目录结构
```
D:\Ap\Modex_on\
├── scripts/                # 工具脚本
├── templates/              # 项目模板
├── projects/               # 项目目录
├── shared/                 # 共享资源
│   └── common_tools/      # 通用工具库（数据处理、可视化、模型评估、文件操作）
├── CLAUDE.md              # 技术规范（必读）
├── README.md              # 本文档
└── 1.md                   # 详细架构设计

项目结构：
项目名/
├── .claude/              # Claude配置
├── code/                 # 主代码
├── data/                 # 数据文件
├── docs/                 # 文档
├── results/              # 结果
├── workspaces/           # 工作空间
└── project_config.yaml   # 项目配置
```

## 🛠️ 技术栈
- **Python**: 3.8+
- **核心库**: numpy, scipy, pandas, matplotlib, openpyxl, pyyaml
- **编码**: UTF-8

## 🔧 常用命令

### 项目管理
```bash
# 创建项目
python scripts/create_project.py --competition 国赛 --year 2025 --problem A --problems 4

# 初始化工作空间
python scripts/init_workspaces.py .

# 状态检查和修复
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
```

## 📋 协作规则

### ✅ 允许操作
- 修改本工作空间内的所有文件
- 使用 `shared/common_tools/` 中的工具
- 保存结果到本工作空间的 `results/` 目录

### ❌ 禁止操作
- 访问其他工作空间的文件
- 修改 `shared/` 目录中的文件
- 跳过结果整合直接提交

### 📋 工作原则
1. 每个窗口专注处理自己的问题
2. 结果保存到对应工作空间的 `results/` 目录
3. 定期检查项目状态，确保状态一致性
4. 发现状态异常时及时运行自动修复
5. 完成后运行结果整合脚本
6. 定期同步进度

## 🛠️ 共享工具库

### 📊 data_processing.py - 数据处理工具
提供完整的数据处理功能，包括数据加载、清洗、标准化、特征工程等。

**主要功能**:
- 智能数据加载（支持CSV/Excel/JSON/TXT）
- 全方位数据清洗（去重、缺失值处理、异常值检测）
- 数据标准化（Min-Max、Z-Score、鲁棒标准化）
- 特征工程（多项式、交互、对数特征）
- 智能数据分割

### 📈 visualization.py - 可视化工具
提供丰富的数据可视化功能，支持高质量图表生成。

**主要功能**:
- 基础图表（折线图、散点图、柱状图、饼图）
- 统计图表（直方图、箱线图、热力图）
- 高级图表（时间序列图、相关性矩阵、多子图）
- 自动生成报告所需图表
- 高质量图表保存（300dpi）

### 🎯 model_evaluation.py - 模型评估工具
提供全面的模型评估功能，支持回归和分类任务。

**主要功能**:
- 计算各类评估指标（MSE、RMSE、MAE、R²、MAPE等）
- 交叉验证和模型稳定性评估
- 特征重要性分析
- 残差分析和模型诊断
- 多模型对比分析
- 自动生成评估报告

### 📁 file_operations.py - 文件操作工具
提供安全的文件操作功能，支持多种格式。

**主要功能**:
- 智能文件保存和加载
- 文件备份（带时间戳）
- 批量文件操作（复制、移动、删除）
- 目录管理和清理
- 操作日志记录

### 使用方法
```python
import sys
sys.path.append('../../shared/common_tools')

from data_processing import DataProcessor
from visualization import VisualizationTools
from model_evaluation import ModelEvaluator
from file_operations import FileOperations

# 使用示例
processor = DataProcessor()
df = processor.load_data('data.xlsx')
df_clean = processor.clean_data(df)

viz = VisualizationTools()
viz.create_report_figures(df_clean, 'results/figures')

evaluator = ModelEvaluator()
metrics = evaluator.calculate_metrics(y_true, y_pred)
```

详细使用说明请查看：`shared/common_tools/README.md`

## 🔄 状态管理系统

### status_manager.py - 项目状态管理工具 ✅ 新增
提供完整的项目状态检测、修复和跟踪功能。

**主要功能**:
- **状态检查**: 检测项目状态异常、问题状态不一致、文件缺失等7种问题
- **自动修复**: 智能修复状态不一致问题，保持项目状态准确
- **进度跟踪**: 实时计算项目整体进度，提供详细的进度统计
- **报告生成**: 自动生成详细的状态报告，包含问题分析和修复建议
- **历史记录**: 记录所有状态检查和修复历史，便于追踪变化

**使用方法**:
```bash
# 在项目目录中运行
cd projects/2025_国赛_A题

# 检查项目状态
python ../../scripts/status_manager.py

# 自动修复状态问题
python ../../scripts/status_manager.py --auto-fix

# 生成详细状态报告
python ../../scripts/status_manager.py --report

# 只查看项目进度
python ../../scripts/status_manager.py --progress

# 交互式修复
python ../../scripts/status_manager.py --interactive
```

**检测的问题类型**:
- 项目状态异常（如"cleaned"状态不正确）
- 问题状态不一致（配置与实际进度不符）
- 工作空间缺失
- 数据文件缺失
- 代码或结果文件缺失

**自动修复范围**:
- ✅ 项目状态更新
- ✅ 问题状态同步
- ❌ 工作空间创建（需手动运行init_workspaces.py）
- ❌ 数据文件创建（需手动添加数据文件）

**状态数据文件**:
- `.status.json` - 状态历史和检查记录
- `status_report.md` - 详细状态报告

详细使用说明请查看：`scripts/README.md`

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

## 🚨 常见问题

### 编码错误
```python
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
```

### 缺少依赖
```bash
pip install missing_package
```

### 项目创建失败
```bash
# 检查Python版本和依赖
python --version
pip install numpy scipy pandas matplotlib openpyxl pyyaml
```

## 🎯 核心优势

### 效率提升
- 多窗口并行工作，效率提升50-70%
- 自动化工具，节省20-30%时间
- 标准化流程，节省30-40%时间

### 质量提升
- 标准化代码模板，保证代码质量
- 统一文档格式，确保文档完整
- 规范化流程，提高结果准确性

### 可维护性
- 清晰的目录结构，便于管理
- 详细文档，便于理解和维护
- 模板和工具复用，便于快速开始

## 📖 重要文档

- **CLAUDE.md** - 技术规范和协作规则（必读）
- **1.md** - 详细架构设计（开发参考）
- **scripts/README.md** - 脚本使用说明

## 🏆 适用竞赛

- ✅ 全国大学生数学建模竞赛（国赛）
- ✅ 美国大学生数学建模竞赛（美赛）
- ✅ 数维杯大学生数学建模竞赛
- ✅ 其他数学建模竞赛

---

**版本**: v1.0.0 | **创建**: 2026-05-20 | **状态**: 可用
