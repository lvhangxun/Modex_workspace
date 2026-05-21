# YYYY_竞赛类型_X题

## 项目信息
- **竞赛类型**: 竞赛类型
- **年份**: YYYY
- **题目编号**: X题

## 快速开始
1. 阅读 `docs/CLAUDE.md` 了解协作规则
2. 运行 `python ../../scripts/init_workspaces.py` 初始化工作空间
3. 在不同窗口中打开各自的工作空间

## 项目结构
```
项目名/
├── .claude/              # Claude配置
├── code/                 # 代码目录
├── data/                 # 数据目录
├── docs/                 # 文档目录
├── results/              # 结果目录
├── workspaces/           # 工作空间目录
└── project_config.yaml   # 项目配置
```

## 常用命令
```bash
# 初始化工作空间
python ../../scripts/init_workspaces.py

# 整合结果
python ../../scripts/merge_results.py

# 清理项目
python ../../scripts/cleanup_project.py
```

## 重要文档
- **协作文档**: `docs/CLAUDE.md`
- **项目计划**: `docs/PLAN.md`

---

*版本*: 1.0.0