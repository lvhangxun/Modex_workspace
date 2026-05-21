# 问题{N}工作空间 - 专用指导文档

## 你的任务
专注处理问题{N}的完整建模流程：
1. **题目分析**: 理解问题{N}的具体要求和附件数据
2. **模型建立**: 根据题目要求建立合适的数学模型
3. **算法实现**: 编写代码实现模型求解
4. **结果验证**: 验证结果的合理性和准确性

## 工作目录
- **代码文件**: `code/problem_{N:02d}.py`
- **数据文件**: `data/附件{N}.xlsx`
- **结果目录**: `results/`
- **配置文件**: `.claude/settings.local.json`

## 重要约束

### 工作范围约束
- ✅ **可以做的**:
  - 修改本工作空间内的任何文件
  - 使用 `shared/common_tools/` 中的通用工具
  - 在 `results/` 目录中保存任何结果
  - 阅读主项目的文档和配置

- ❌ **不可以做的**:
  - 访问或修改其他工作空间的文件
  - 修改主项目 `code/` 目录中的文件
  - 删除或移动其他工作空间的结果
  - 修改主项目的配置文件

### 数据访问约束
- **只读数据**: 主项目的 `data/` 目录
- **读写数据**: 本工作空间的 `data/` 目录
- **共享数据**: `shared/` 目录的参考资料

### 结果输出约束
- **必须保存到**: `results/` 目录
- **推荐格式**:
  - 图表: `results/figures/fig_描述.png`
  - 数据表: `results/tables/table_描述.csv`
  - 报告: `results/report.md`

## 工作流程

### 第1步: 题目分析
1. 阅读主项目的 `docs/题目分析.md`
2. 查看本工作空间的 `data/附件{N}.xlsx`
3. 理解问题{N}的具体要求
4. 确定建模方法和算法选择

### 第2步: 模型建立
1. 在 `code/problem_{N:02d}.py` 中编写模型代码
2. 使用 `shared/common_tools/` 中的工具函数
3. 确保代码有清晰的注释和文档
4. 测试模型的基本功能

### 第3步: 算法实现
1. 实现模型的求解算法
2. 处理数据和参数设置
3. 添加错误处理和边界条件
4. 优化算法性能

### 第4步: 结果验证
1. 运行代码生成结果
2. 检查结果的合理性和准确性
3. 生成可视化图表
4. 编写结果报告

### 第5步: 完成任务
1. 确保所有结果保存到 `results/` 目录
2. 更新本工作空间的状态
3. 通知主项目进行结果整合
4. 准备好论文撰写材料

## 参考资源

### 共享工具
- **数据处理**: `../../../shared/common_tools/data_processing.py`
- **可视化**: `../../../shared/common_tools/visualization.py`
- **模型评估**: `../../../shared/common_tools/model_evaluation.py`

### 主项目文档
- **协作文档**: `../../docs/CLAUDE.md`
- **项目计划**: `../../docs/PLAN.md`
- **进度跟踪**: `../../docs/进度跟踪.md`

### 代码模板
- **配置模板**: `../../code/config.py`
- **工具模板**: `../../code/utils.py`
- **主程序模板**: `../../code/main.py`

## 质量标准

### 代码质量
- ✅ 有清晰的注释和文档
- ✅ 遵循PEP 8代码规范
- ✅ 有适当的错误处理
- ✅ 有单元测试（如需要）

### 结果质量
- ✅ 结果有明确的物理意义
- ✅ 有充分的结果验证
- ✅ 图表清晰美观
- ✅ 报告完整准确

### 文档质量
- ✅ 有完整的结果报告
- ✅ 有清晰的图表说明
- ✅ 有详细的计算过程
- ✅ 有合理的结论分析

## 常见问题

### Q1: 如何使用共享工具？
```python
# 添加共享工具路径
import sys
sys.path.append('../../../shared/common_tools')

# 导入工具函数
from data_processing import load_data, clean_data
from visualization import plot_results, save_figure
```

### Q2: 如何访问主项目的数据？
```python
# 使用相对路径访问主项目数据
data_path = '../../data/附件{N}.xlsx'
data = pd.read_excel(data_path)
```

### Q3: 如何保存结果到标准格式？
```python
# 保存图表
plt.figure()
plt.plot(x, y)
plt.savefig('results/figures/fig1_result.png', dpi=300)

# 保存数据表
df.to_csv('results/tables/table1_results.csv', index=False)

# 保存报告
with open('results/report.md', 'w', encoding='utf-8') as f:
    f.write('# 问题{N}结果报告\n')
```

## 完成检查清单

在完成任务前，请确认以下项目：

### 代码检查
- [ ] 代码可以正常运行
- [ ] 没有明显的bug或错误
- [ ] 有清晰的注释和文档
- [ ] 遵循代码规范

### 结果检查
- [ ] 所有结果保存到 `results/` 目录
- [ ] 图表格式正确（PNG, 300dpi）
- [ ] 数据表格式正确（CSV, UTF-8）
- [ ] 有完整的结果报告

### 验证检查
- [ ] 结果经过充分验证
- [ ] 有合理的误差分析
- [ ] 有清晰的结论说明
- [ ] 准备好论文材料

## 联系和协调

### 需要协调时
1. 查看主项目的 `docs/进度跟踪.md`
2. 在主项目的CLAUDE.md中留言
3. 使用结果整合脚本进行协调

### 完成任务时
1. 更新本工作空间的状态
2. 运行结果整合脚本
3. 通知其他工作空间
4. 准备论文撰写

---

**工作空间ID**: workspace_problem_{N:02d}
**负责问题**: 问题{N}
**创建时间**: YYYY-MM-DD
**最后更新**: YYYY-MM-DD
**状态**: 进行中