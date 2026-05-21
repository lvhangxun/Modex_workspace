# 2025_国赛_A题

## 🎯 项目信息
- **竞赛类型**: 国赛
- **年份**: 2025
- **题目编号**: A题
- **项目状态**: active ✅ (状态已修复)
- **整体进度**: 100% ✅
- **最后状态检查**: 2026-05-21 12:08:57

## 🚀 4个对话框快速启动

### 对话框1 - 主管理者
**启动提示词**：
```
你现在是数学建模项目的主管理者，负责整体协调和整合。
工作目录：D:\Ap\Modex_on\projects\2025_国赛_A题
请先阅读.claude/rules.md了解具体职责。
```

### 对话框2 - 问题1专家
**启动提示词**：
```
你现在是数学建模大师，现在你专注完成问题1。
工作目录：D:\Ap\Modex_on\projects\2025_国赛_A题\workspaces\workspace_problem_01
请先阅读CLAUDE.md和.claude/rules.md了解具体任务。
```

### 对话框3 - 问题2专家
**启动提示词**：
```
你现在是数学建模大师，现在你专注完成问题2。
工作目录：D:\Ap\Modex_on\projects\2025_国赛_A题\workspaces\workspace_problem_02
请先阅读CLAUDE.md和.claude/rules.md了解具体任务。
```

### 对话框4 - 问题3专家
**启动提示词**：
```
你现在是数学建模大师，现在你专注完成问题3。
工作目录：D:\Ap\Modex_on\projects\2025_国赛_A题\workspaces\workspace_problem_03
请先阅读CLAUDE.md和.claude/rules.md了解具体任务。
```

## 📊 工作空间状态
- **问题1**: [x] 已完成 ✅
- **问题2**: [x] 已完成 ✅
- **问题3**: [x] 已完成 ✅ (状态已修复)
- **问题4**: [x] 已完成 ✅ (状态已修复)

**状态管理**: 使用 `python ../../scripts/status_manager.py --progress` 查看实时进度

## 🔧 常用命令
```bash
# 状态管理
python ../../scripts/status_manager.py              # 检查项目状态
python ../../scripts/status_manager.py --auto-fix    # 自动修复状态问题
python ../../scripts/status_manager.py --report      # 生成状态报告
python ../../scripts/status_manager.py --progress    # 查看项目进度

# 整合结果
python ../../scripts/merge_results.py

# 清理项目
python ../../scripts/cleanup_project.py

# 检查工作空间
ls workspaces/
```

## 📖 重要文档
- **协作文档**: `docs/CLAUDE.md`
- **项目计划**: `docs/PLAN.md`
- **工作区说明**: `../../README.md`

## 🛠️ 共享工具库
本项目可以使用工作区提供的共享工具库，大幅提升开发效率：

**核心工具**:
- `data_processing.py` - 数据处理（加载、清洗、标准化）
- `visualization.py` - 可视化（图表生成、报告制作）
- `model_evaluation.py` - 模型评估（指标计算、报告生成）
- `file_operations.py` - 文件操作（保存、备份、管理）

**快速使用**:
```python
import sys
sys.path.append('../../shared/common_tools')

from data_processing import DataProcessor
from visualization import VisualizationTools

processor = DataProcessor()
viz = VisualizationTools()

# 数据处理和可视化
df = processor.load_data('data/附件1.xlsx')
df_clean = processor.clean_data(df)
viz.create_report_figures(df_clean, 'results/figures')
```

详细文档: `../../shared/common_tools/README.md`

## 🔄 状态管理系统

本项目集成了智能状态管理系统，确保项目状态与实际工作进展保持一致。

### 核心功能
- **状态检测**: 自动检测7种状态问题
- **自动修复**: 智能修复状态不一致问题
- **进度跟踪**: 实时计算项目整体进度
- **报告生成**: 生成详细的状态分析报告

### 使用方法
```bash
# 检查项目状态
python ../../scripts/status_manager.py

# 自动修复状态问题
python ../../scripts/status_manager.py --auto-fix

# 生成状态报告
python ../../scripts/status_manager.py --report

# 查看项目进度
python ../../scripts/status_manager.py --progress
```

### 状态文件
- `.status.json` - 状态历史和检查记录
- `status_report.md` - 详细的状态分析报告

### 当前项目状态
- **整体进度**: 100% ✅
- **状态一致性**: 完全一致 ✅
- **最后检查**: 2026-05-21 12:08:57
- **状态问题**: 0个 ✅

详细说明: `../../scripts/README.md`

---

*版本*: 2.0.0 | **状态*: 可用 | **最后更新*: 2026-05-21 | **状态管理*: ✅ 已集成