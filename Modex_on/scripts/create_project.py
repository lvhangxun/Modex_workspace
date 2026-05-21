#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
项目创建脚本
功能：从模板创建新的数学建模项目
"""

import os
import shutil
import yaml
import json
from datetime import datetime
import argparse


class ProjectCreator:
    def __init__(self, workspace_root="D:\\Ap\\Modex_on"):
        self.workspace_root = workspace_root
        self.templates_dir = os.path.join(workspace_root, "templates")
        self.projects_dir = os.path.join(workspace_root, "projects")

    def create_project(self, competition, year, problem_letter, problems_count=4):
        """
        创建新项目

        Args:
            competition: 竞赛类型 (国赛, 美赛, 数维杯)
            year: 年份
            problem_letter: 题目编号 (A, B, C, D)
            problems_count: 问题数量

        Returns:
            bool: 创建是否成功
        """
        # 生成项目名称
        project_name = f"{year}_{competition}_{problem_letter}题"
        project_path = os.path.join(self.projects_dir, project_name)

        # 检查项目是否已存在
        if os.path.exists(project_path):
            print(f"[ERROR] 项目 {project_name} 已存在！")
            return False

        # 创建项目目录
        os.makedirs(project_path)
        print(f"[OK] 创建项目目录: {project_path}")

        # 复制模板结构
        template_path = os.path.join(self.templates_dir, "national_competition", "project_template")
        if os.path.exists(template_path):
            self.copy_template_structure(template_path, project_path)
        else:
            self.create_default_structure(project_path, problems_count)

        # 创建配置文件
        self.create_project_config(project_path, competition, year, problem_letter, problems_count)

        # 创建基础文档
        self.create_base_documents(project_path, project_name, competition, year, problem_letter)

        # 创建Claude配置
        self.create_claude_config(project_path)

        # 创建数据目录结构
        self.create_data_structure(project_path, problems_count)

        # 创建结果目录结构
        self.create_results_structure(project_path, problems_count)

        print(f"[OK] 项目 {project_name} 创建成功！")
        print(f"[PATH] 项目路径: {project_path}")
        print(f"[NEXT] 下一步: cd {project_name} && python ../../scripts/init_workspaces.py")
        return True

    def copy_template_structure(self, template_path, project_path):
        """复制模板结构"""
        print("[INFO] 复制模板结构...")
        for item in os.listdir(template_path):
            src = os.path.join(template_path, item)
            dst = os.path.join(project_path, item)
            if os.path.isdir(src):
                if item != 'workspace':  # 工作空间在初始化时创建
                    shutil.copytree(src, dst)
            else:
                shutil.copy2(src, dst)
        print("[OK] 模板结构复制完成")

    def create_default_structure(self, project_path, problems_count):
        """创建默认目录结构"""
        print("[INFO] 创建默认目录结构...")
        directories = [
            "code", "data/raw", "data/processed", "docs", "results/integrated/figures",
            "results/integrated/tables", "figures", "papers/draft", "papers/final",
            "workspaces"
        ]

        # 创建问题特定的目录
        for i in range(1, problems_count + 1):
            problem_id = f"problem_{i:02d}"
            directories.extend([
                f"results/{problem_id}/figures",
                f"results/{problem_id}/tables"
            ])

        for directory in directories:
            os.makedirs(os.path.join(project_path, directory), exist_ok=True)

        print("[OK] 默认目录结构创建完成")

    def create_project_config(self, project_path, competition, year, problem_letter, problems_count):
        """创建项目配置文件"""
        print("[NOTE] 创建项目配置文件...")
        config = {
            'project': {
                'name': f"{year}_{competition}_{problem_letter}题",
                'competition': competition,
                'year': year,
                'problem_letter': problem_letter,
                'created_date': datetime.now().strftime("%Y-%m-%d"),
                'status': 'active'
            },
            'problems': [],
            'workspace_settings': {
                'collaboration_mode': 'by_problem',
                'shared_resources': True,
                'auto_merge': True,
                'isolation_level': 'full'
            },
            'tech_stack': {
                'primary_language': 'python',
                'secondary_languages': ['matlab'],
                'python_version': '3.8+',
                'required_packages': ['numpy', 'scipy', 'pandas', 'matplotlib', 'openpyxl']
            }
        }

        # 添加问题配置
        for i in range(1, problems_count + 1):
            problem_id = f"problem_{i:02d}"
            config['problems'].append({
                'id': problem_id,
                'name': f"问题{i}",
                'description': '',
                'status': 'pending',
                'workspace': f"workspaces/workspace_{problem_id}",
                'data_files': [f"data/附件{i}.xlsx"],
                'code_file': f"code/problem_{i:02d}.py",
                'result_dir': f"results/{problem_id}"
            })

        # 保存配置文件
        config_path = os.path.join(project_path, "project_config.yaml")
        with open(config_path, 'w', encoding='utf-8') as f:
            yaml.dump(config, f, default_flow_style=False, allow_unicode=False)

        print("[OK] 项目配置文件创建完成")

    def create_base_documents(self, project_path, project_name, competition, year, problem_letter):
        """创建基础文档"""
        print("[NOTE] 创建基础文档...")

        # 更新README.md
        readme_content = f"""# {project_name}

## 项目信息
- **竞赛类型**: {competition}
- **年份**: {year}
- **题目编号**: {problem_letter}题
- **创建时间**: {datetime.now().strftime("%Y-%m-%d")}
- **项目状态**: 进行中

## 快速开始
1. 阅读 `docs/CLAUDE.md` 了解协作规则
2. 运行 `init_workspaces.py` 初始化工作空间
3. 在不同窗口中打开各自的工作空间

## 项目结构
```
{project_name}/
├── .claude/              # Claude配置
├── code/                 # 代码目录
├── data/                 # 数据目录
├── docs/                 # 文档目录
├── results/              # 结果目录
├── workspaces/           # 工作空间目录
└── project_config.yaml   # 项目配置
```

## 使用说明
详细的协作说明请查看 `docs/CLAUDE.md`

## 问题概览

### 问题1
- **工作空间**: `workspaces/workspace_problem_01/`
- **数据文件**: `data/附件1.xlsx`
- **状态**: 待开始

### 问题2
- **工作空间**: `workspaces/workspace_problem_02/`
- **数据文件**: `data/附件2.xlsx`
- **状态**: 待开始

### 问题3
- **工作空间**: `workspaces/workspace_problem_03/`
- **数据文件**: `data/附件3.xlsx`
- **状态**: 待开始

### 问题4
- **工作空间**: `workspaces/workspace_problem_04/`
- **数据文件**: `data/附件4.xlsx`
- **状态**: 待开始

## 技术栈
- **主要语言**: Python 3.8+
- **辅助语言**: MATLAB (可选)
- **核心库**: numpy, scipy, pandas, matplotlib
- **数据处理**: openpyxl, pandas

## 常用命令

### 初始化工作空间
```bash
python ../../scripts/init_workspaces.py
```

### 整合结果
```bash
python ../../scripts/merge_results.py
```

### 清理项目
```bash
python ../../scripts/cleanup_project.py
```

## 文档链接
- **协作文档**: [docs/CLAUDE.md](docs/CLAUDE.md)
- **项目计划**: [docs/PLAN.md](docs/PLAN.md)
- **工作区说明**: [../../README.md](../../README.md)
- **详细设计**: [../../1.md](../../1.md)

## 进度跟踪
详细进度请查看 `docs/CLAUDE.md` 中的进度跟踪部分。

## 注意事项
1. 每个工作空间专注处理自己的问题
2. 不要访问其他工作空间的文件
3. 使用共享工具时注意路径设置
4. 定期更新进度状态

## 获取帮助
- 查看协作文档: `docs/CLAUDE.md`
- 查看脚本说明: `../../scripts/README.md`
- 查看工具说明: `../../shared/common_tools/README.md`

---
*创建时间: {datetime.now().strftime("%Y-%m-%d")}*
*最后更新: {datetime.now().strftime("%Y-%m-%d")}*
*版本*: 1.0.0
"""

        readme_path = os.path.join(project_path, "README.md")
        with open(readme_path, 'w', encoding='utf-8') as f:
            f.write(readme_content)

        print("[OK] 基础文档创建完成")

    def create_claude_config(self, project_path):
        """创建Claude配置"""
        print("[NOTE] 创建Claude配置...")
        claude_dir = os.path.join(project_path, ".claude")
        os.makedirs(claude_dir, exist_ok=True)

        # 创建settings.local.json
        settings = {
            "permissions": {
                "allow": [
                    "Bash(python code/*.py)",
                    "Bash(python -m py_compile code/*.py)",
                    "Read(data/*)",
                    "Read(docs/*)",
                    "Write(results/*/*)",
                    "Write(results/*/*/*)",
                    "Read(../../shared/common_tools/*)"
                ]
            }
        }

        settings_path = os.path.join(claude_dir, "settings.local.json")
        with open(settings_path, 'w', encoding='utf-8') as f:
            json.dump(settings, f, indent=2, ensure_ascii=False)

        # 创建rules.md
        rules_content = """# 项目工作规则

## 基本原则
1. 每个工作空间专注处理自己的问题
2. 不访问其他工作空间的文件
3. 使用共享工具和资源
4. 定期同步进度和结果

## 工作流程
1. 在各自工作空间中完成任务
2. 结果保存到对应的results/目录
3. 完成后更新进度状态
4. 使用merge_results.py整合结果

## 禁止行为
- 修改其他工作空间的文件
- 删除共享资源
- 跳过结果整合

## 获取帮助
- 查看主项目的CLAUDE.md
- 查看工作空间的CLAUDE.md
- 查看shared/common_tools/的说明文档
"""

        rules_path = os.path.join(claude_dir, "rules.md")
        with open(rules_path, 'w', encoding='utf-8') as f:
            f.write(rules_content)

        print("[OK] Claude配置创建完成")

    def create_data_structure(self, project_path, problems_count):
        """创建数据目录结构"""
        print("[DIR] 创建数据目录结构...")
        data_dir = os.path.join(project_path, "data")

        # 创建原始数据和处理后数据目录
        os.makedirs(os.path.join(data_dir, "raw"), exist_ok=True)
        os.makedirs(os.path.join(data_dir, "processed"), exist_ok=True)

        # 创建数据说明文件
        data_readme = """# 数据目录说明

## 目录结构
- `raw/`: 原始数据文件，从题目附件中复制
- `processed/`: 处理后的数据文件

## 数据文件说明
请将题目附件数据文件复制到 `raw/` 目录中：
- 附件1.xlsx → raw/附件1.xlsx
- 附件2.xlsx → raw/附件2.xlsx
- 附件3.xlsx → raw/附件3.xlsx
- 附件4.xlsx → raw/附件4.xlsx

## 数据处理规范
1. 保持原始数据不变
2. 处理后的数据保存到 `processed/` 目录
3. 使用清晰的数据文件命名
4. 添加数据处理说明文档
"""

        readme_path = os.path.join(data_dir, "README.md")
        with open(readme_path, 'w', encoding='utf-8') as f:
            f.write(data_readme)

        print("[OK] 数据目录结构创建完成")

    def create_results_structure(self, project_path, problems_count):
        """创建结果目录结构"""
        print("[DIR] 创建结果目录结构...")
        results_dir = os.path.join(project_path, "results")

        # 创建整合结果目录
        integrated_dir = os.path.join(results_dir, "integrated")
        os.makedirs(os.path.join(integrated_dir, "figures"), exist_ok=True)
        os.makedirs(os.path.join(integrated_dir, "tables"), exist_ok=True)

        # 创建结果说明文件
        results_readme = """# 结果目录说明

## 目录结构
- `problem_01/`: 问题1的结果
- `problem_02/`: 问题2的结果
- `problem_03/`: 问题3的结果
- `problem_04/`: 问题4的结果
- `integrated/`: 整合后的结果

## 结果文件规范
每个问题的结果目录包含：
- `figures/`: 图表文件（PNG格式，300dpi）
- `tables/`: 数据表格（CSV格式，UTF-8编码）

## 文件命名规范
- 图表：`fig_描述.png` （如：fig1_model_result.png）
- 表格：`table_描述.csv` （如：table1_model_params.csv）
- 报告：`report.md`

## 结果整合
使用 `merge_results.py` 脚本自动整合各工作空间的结果。
"""

        readme_path = os.path.join(results_dir, "README.md")
        with open(readme_path, 'w', encoding='utf-8') as f:
            f.write(results_readme)

        print("[OK] 结果目录结构创建完成")


def main():
    parser = argparse.ArgumentParser(
        description="创建新的数学建模项目",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  python create_project.py --competition 国赛 --year 2025 --problem A --problems 4
  python create_project.py --competition 美赛 --year 2025 --problem B --problems 3
  python create_project.py --competition 数维杯 --year 2025 --problem C
        """
    )
    parser.add_argument("--competition", type=str, default="国赛",
                        help="竞赛类型 (国赛, 美赛, 数维杯)")
    parser.add_argument("--year", type=int, default=2025,
                        help="年份 (如: 2025)")
    parser.add_argument("--problem", type=str, default="A",
                        help="题目编号 (A, B, C, D)")
    parser.add_argument("--problems", type=int, default=4,
                        help="问题数量 (默认: 4)")

    args = parser.parse_args()

    # 验证参数
    valid_problems = ['A', 'B', 'C', 'D', 'E', 'F']
    if args.problem.upper() not in valid_problems:
        print(f"[ERROR] 错误的题目编号: {args.problem}")
        print(f"   有效选项: {', '.join(valid_problems)}")
        exit(1)

    if args.problems < 1 or args.problems > 10:
        print(f"[ERROR] 错误的问题数量: {args.problems}")
        print("   有效范围: 1-10")
        exit(1)

    print("=" * 50)
    print("[START] 数学建模项目创建器")
    print("=" * 50)
    print(f"[INFO] 项目信息:")
    print(f"   竞赛类型: {args.competition}")
    print(f"   年份: {args.year}")
    print(f"   题目编号: {args.problem}题")
    print(f"   问题数量: {args.problems}")
    print("=" * 50)

    # 创建项目
    creator = ProjectCreator()
    success = creator.create_project(
        competition=args.competition,
        year=args.year,
        problem_letter=args.problem.upper(),
        problems_count=args.problems
    )

    if not success:
        exit(1)

    print("=" * 50)
    print("[DONE] 项目创建完成！")
    print("=" * 50)


if __name__ == "__main__":
    main()