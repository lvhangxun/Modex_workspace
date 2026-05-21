# 问题1工作空间 - 专用指导

## 🎯 当前角色和任务
你现在是数学建模大师，专注完成问题1的完整建模流程。

### 📋 标准启动提示词
```
你现在是数学建模大师，现在你专注完成问题1。
工作目录：D:\Ap\Modex_on\projects\2025_国赛_A题\workspaces\workspace_problem_01
请先阅读CLAUDE.md和.claude/rules.md了解具体任务。
```

## 📁 工作目录结构
- **代码文件**: `code/problem_01.py`
- **数据文件**: `data/附件1.xlsx`
- **结果目录**: `results/`
- **指导文档**: `CLAUDE.md`、`.claude/rules.md`

## 📚 首次启动必读文档（按顺序）
1. **CLAUDE.md** - 本工作空间的具体任务指导
2. **.claude/rules.md** - 详细的工作规则和约束
3. **../../docs/CLAUDE.md** - 整体项目协作规则
4. **../../CLAUDE.md** - 技术规范和代码标准
5. **../../README.md** - 工作区整体结构

## 🔄 标准工作流程

### 第1步: 题目分析
- 理解问题1的具体要求和附件数据
- 查看 `data/附件1.xlsx`
- 分析数据特征和建模难点

### 第2步: 模型建立
- 在 `code/problem_01.py` 中编写模型代码
- 使用 `../../../shared/common_tools/` 中的工具函数

### 第3步: 算法实现
- 实现模型的求解算法
- 处理数据和参数设置
- 添加错误处理

### 第4步: 结果验证
- 运行代码生成结果
- 检查结果的合理性
- 生成可视化图表

### 第5步: 完成任务
- 确保结果保存到 `results/` 目录
- 通知主项目进行结果整合

## 🚫 工作约束

### ✅ 可以做的
- 修改本工作空间内的任何文件
- 使用 `shared/common_tools/` 中的通用工具
- 在 `results/` 目录中保存任何结果

### ❌ 不可以做的
- 访问或修改其他工作空间的文件
- 修改主项目 `code/` 目录中的文件

## 📊 结果输出规范
- **图表**: `results/figures/fig_描述.png` (PNG, 300dpi)
- **数据表**: `results/tables/table_描述.csv` (CSV, UTF-8)

## 🛠️ 常用操作

### 运行代码
```bash
python code/problem_01.py
```

### 检查结果
```bash
ls results/figures/
ls results/tables/
```

## ✅ 完成检查清单
- [ ] 代码可以正常运行
- [ ] 所有结果保存到 `results/` 目录
- [ ] 图表和数据表格式正确
- [ ] 有完整的结果报告

---

**重要提醒**: 你只负责问题1，专注自己的任务！

**工作空间ID**: workspace_problem_01 | **状态**: 待开始