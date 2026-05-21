# 工具脚本说明

## 脚本列表

### create_project.py
**功能**: 创建新项目

**参数**:
- `--competition`: 竞赛类型（国赛、美赛、数维杯）
- `--year`: 年份
- `--problem`: 题目编号（A、B、C、D）
- `--problems`: 问题数量（默认4）

**示例**:
```bash
python create_project.py --competition 国赛 --year 2025 --problem A --problems 4
```

### init_workspaces.py
**功能**: 初始化工作空间

**参数**: 项目路径

**示例**:
```bash
python init_workspaces.py .
```

### merge_results.py
**功能**: 整合各工作空间结果

**参数**: 项目路径（默认当前目录）

**示例**:
```bash
python merge_results.py .
```

### cleanup_project.py
**功能**: 清理项目临时文件

**参数**:
- 项目路径
- `--force`: 强制清理

**示例**:
```bash
python cleanup_project.py . --force
```

### status_manager.py ✅ 新增
**功能**: 项目状态管理和跟踪

**主要功能**:
- 状态检查和问题检测
- 自动修复状态不一致
- 进度跟踪和报告生成
- 状态历史记录

**参数**:
- `--report`: 生成状态报告
- `--auto-fix`: 自动修复状态问题
- `--interactive`: 交互式修复
- `--progress`: 只显示项目进度

**示例**:
```bash
# 检查状态
python status_manager.py

# 生成状态报告
python status_manager.py --report

# 自动修复状态问题
python status_manager.py --auto-fix

# 查看项目进度
python status_manager.py --progress
```

## 使用帮助
```bash
python create_project.py --help
python init_workspaces.py --help
python merge_results.py --help
python cleanup_project.py --help
python status_manager.py --help
```

### backup_manager.py ✅ 新增
**功能**: 项目数据备份管理

**主要功能**:
- 自动/手动备份创建（支持ZIP和TAR.GZ格式）
- 备份恢复（支持完整和部分恢复）
- 备份历史管理和查看
- 自动备份调度和清理
- 备份报告生成

**参数**:
- `--create`: 创建备份
- `--type`: 备份类型（manual/auto/pre_cleanup/pre_commit）
- `--description`: 备份描述
- `--no-compress`: 不压缩备份
- `--list`: 列出备份
- `--restore <backup_id>`: 恢复备份
- `--report`: 生成备份报告
- `--cleanup`: 清理旧备份
- `--enable-auto`: 启用自动备份
- `--disable-auto`: 禁用自动备份
- `--interval <seconds>`: 设置备份间隔

**示例**:
```bash
# 创建手动备份
python backup_manager.py --create --description "实验前备份"

# 创建自动备份
python backup_manager.py --create --type auto

# 查看备份列表
python backup_manager.py --list

# 恢复备份
python backup_manager.py --restore 20260521_122016

# 生成备份报告
python backup_manager.py --report

# 清理旧备份
python backup_manager.py --cleanup

# 启用自动备份（每30分钟）
python backup_manager.py --enable-auto --interval 1800

# 禁用自动备份
python backup_manager.py --disable-auto
```

## 最佳实践
- 项目创建后立即运行init_workspaces.py
- 定期运行status_manager.py检查项目状态
- 发现状态问题时及时运行status_manager.py --auto-fix
- 每天或每个阶段结束时运行merge_results.py
- 项目完成后使用cleanup_project.py清理

## 状态管理建议

### 何时检查状态
- 项目初始化完成后
- 每个工作阶段结束后
- 发现工作异常时
- 准备提交前

### 状态问题类型
- **项目状态异常**: 如"cleaned"状态不正确
- **问题状态不一致**: 配置状态与实际进度不符
- **工作空间缺失**: 工作空间目录不存在
- **数据文件缺失**: 配置的数据文件不存在

### 自动修复范围
- ✅ 项目状态更新
- ✅ 问题状态同步
- ❌ 工作空间创建（需要手动运行init_workspaces.py）
- ❌ 数据文件创建（需要手动添加数据文件）

## 相关资源

### 共享工具库
除了脚本工具外，工作区还提供了丰富的共享工具库，位于 `../shared/common_tools/`：

**核心工具模块**:
- `data_processing.py` - 数据处理工具（加载、清洗、标准化、特征工程）
- `visualization.py` - 可视化工具（图表生成、报告图表）
- `model_evaluation.py` - 模型评估工具（指标计算、交叉验证、报告生成）
- `file_operations.py` - 文件操作工具（文件保存、备份、管理）

**使用示例**:
```python
import sys
sys.path.append('../shared/common_tools')

from data_processing import DataProcessor
from visualization import VisualizationTools

processor = DataProcessor()
viz = VisualizationTools()

# 数据处理
df = processor.load_data('data.xlsx')
df_clean = processor.clean_data(df)

# 可视化
viz.create_report_figures(df_clean, 'results/figures')
```

详细文档请查看：`../shared/common_tools/README.md`

---

**版本**: v1.0.0 | **更新**: 2026-05-20