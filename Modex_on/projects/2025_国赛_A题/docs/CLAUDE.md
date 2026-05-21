# 项目协作文档 - 2025_国赛_A题

## 项目概述
- **竞赛类型**: 国赛
- **题目编号**: A题
- **项目状态**: 测试完成
- **技术栈**: Python (主要), MATLAB (辅助)

## 多窗口协作设置
- **窗口1**: `workspaces/workspace_problem_01/` - 处理问题1
- **窗口2**: `workspaces/workspace_problem_02/` - 处理问题2
- **窗口3**: `workspaces/workspace_problem_03/` - 处理问题3
- **窗口4**: `workspaces/workspace_problem_04/` - 处理问题4

## 协作规则

### 基本原则
1. 每个窗口只处理自己负责的问题
2. 不访问其他工作空间的文件
3. 使用 `shared/common_tools/` 的通用工具
4. 定期更新主项目的进度文档

### 工作流程
1. 在各自工作空间中完成任务
2. 结果保存在对应工作空间的 `results/` 目录
3. 完成后更新本工作空间的状态
4. 使用 `merge_results.py` 整合所有结果
5. 在主项目的文档中更新进度

### 禁止行为
- ❌ 修改其他工作空间的文件
- ❌ 在主项目目录中直接修改代码
- ❌ 跳过结果整合直接提交
- ❌ 删除其他工作空间的结果

## 进度跟踪

### 问题进度
- **问题1**: [x] 已完成
- **问题2**: [x] 已完成
- **问题3**: [ ] 待开始
- **问题4**: [ ] 待开始

### 里程碑
- [x] 所有工作空间初始化完成
- [x] 部分问题建模完成
- [ ] 所有问题求解完成
- [ ] 所有结果验证完成
- [ ] 结果整合完成

## 常用命令

### 项目管理
```bash
# 初始化工作空间
python ../../scripts/init_workspaces.py

# 整合结果
python ../../scripts/merge_results.py

# 清理项目
python ../../scripts/cleanup_project.py
```

### 工作空间操作
```bash
# 进入工作空间
cd workspaces/workspace_problem_01/

# 查看工作空间状态
cat .claude/rules.md

# 运行问题代码
python code/problem_01.py
```

## 获取帮助
- 查看工作区总体文档: `../../README.md`
- 查看脚本使用说明: `../../scripts/README.md`
- 查看共享工具说明: `../../shared/common_tools/README.md`

---

*版本*: 1.0.0