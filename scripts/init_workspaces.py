#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
工作空间初始化脚本
功能：为现有项目创建独立的工作空间
"""

import os
import yaml
import json
import shutil
from datetime import datetime


class WorkspaceInitializer:
    def __init__(self, project_path):
        self.project_path = project_path
        self.config_path = os.path.join(project_path, "project_config.yaml")
        self.config = self.load_config()

    def load_config(self):
        """加载项目配置"""
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        return None

    def initialize_workspaces(self):
        """初始化所有工作空间"""
        if not self.config:
            print("[ERROR] 无法加载项目配置！")
            print(f"   请确保项目路径正确: {self.project_path}")
            return False

        problems = self.config.get('problems', [])
        if not problems:
            print("[ERROR] 项目配置中没有找到问题配置！")
            return False

        print("=" * 50)
        print("[TOOL] 工作空间初始化器")
        print("=" * 50)
        print(f"[INFO] 项目路径: {self.project_path}")
        print(f"[DATA] 问题数量: {len(problems)}")
        print("=" * 50)

        success_count = 0
        for problem in problems:
            if self.create_workspace(problem):
                success_count += 1

        print("=" * 50)
        if success_count == len(problems):
            print(f"[OK] 所有工作空间初始化完成！({success_count}/{len(problems)})")
        else:
            print(f"[WARNING] 部分工作空间初始化完成！({success_count}/{len(problems)})")
        print("=" * 50)

        # 显示启动指南
        self.show_startup_guide(problems)

        return success_count == len(problems)

    def create_workspace(self, problem_config):
        """创建单个工作空间"""
        problem_id = problem_config['id']
        problem_name = problem_config['name']
        workspace_name = f"workspace_{problem_id}"
        workspace_path = os.path.join(self.project_path, "workspaces", workspace_name)

        print(f"\n[NOTE] 创建工作空间: {workspace_name} ({problem_name})")

        # 检查是否已存在
        if os.path.exists(workspace_path):
            print(f"   [WARNING] 工作空间已存在，跳过创建")
            return True

        # 创建工作空间目录结构
        self.create_workspace_structure(workspace_path)

        # 创建Claude配置
        self.create_workspace_claude_config(workspace_path, problem_config)

        # 复制数据文件
        self.copy_data_files(workspace_path, problem_config)

        # 创建工作空间CLAUDE.md
        self.create_workspace_claude_md(workspace_path, problem_config)

        # 创建代码文件模板
        self.create_problem_code_template(workspace_path, problem_config)

        print(f"   [OK] 工作空间 {workspace_name} 创建完成")
        return True

    def create_workspace_structure(self, workspace_path):
        """创建工作空间目录结构"""
        directories = [
            "code", "data", "results/figures", "results/tables"
        ]

        for directory in directories:
            full_path = os.path.join(workspace_path, directory)
            os.makedirs(full_path, exist_ok=True)

    def create_workspace_claude_config(self, workspace_path, problem_config):
        """创建工作空间Claude配置"""
        claude_dir = os.path.join(workspace_path, ".claude")
        os.makedirs(claude_dir, exist_ok=True)

        problem_id = problem_config['id']
        problem_num = int(problem_id.split('_')[1])

        # 创建settings.local.json
        settings = {
            "permissions": {
                "allow": [
                    f"Bash(python code/problem_{problem_id}.py)",
                    f"Bash(python -m py_compile code/problem_{problem_id}.py)",
                    "Read(data/*)",
                    "Write(results/*/*)",
                    "Read(../../../shared/common_tools/*)",
                    "Read(../../docs/*)",
                    "Read(../../code/*)"
                ]
            }
        }

        settings_path = os.path.join(claude_dir, "settings.local.json")
        with open(settings_path, 'w', encoding='utf-8') as f:
            json.dump(settings, f, indent=2, ensure_ascii=False)

        # 创建rules.md
        problem_id = problem_config['id']
        problem_name = problem_config['name']
        rules_content = f"""# {problem_name}工作空间 - 数学建模专家

## 🎯 当前角色
你现在是数学建模大师，专注完成{problem_name}的完整建模流程。

## 📋 首次启动必读文档（按顺序）
1. **CLAUDE.md** - 了解{problem_name}的具体任务和工作约束
2. **../../docs/CLAUDE.md** - 了解整体项目协作规则
3. **../../CLAUDE.md** - 掌握技术规范和代码标准
4. **../../README.md** - 了解工作区整体结构
5. **code/{problem_id}.py** - 查看代码模板

## 🔄 标准工作流程

### 第1步: 题目分析（必做）
1. 阅读题目要求，理解{problem_name}的具体需求
2. 查看数据文件：`data/附件{problem_id[-2:]}.xlsx`
3. 分析数据特征和建模难点
4. 确定建模方法和算法选择

### 第2步: 模型建立（必做）
1. 根据题目要求建立数学模型
2. 在`code/{problem_id}.py`中编写模型代码
3. 使用`../../shared/common_tools/`中的工具函数
4. 确保代码有清晰的注释和文档

### 第3步: 算法实现（必做）
1. 实现模型的求解算法
2. 处理数据和参数设置
3. 添加错误处理和边界条件
4. 优化算法性能

### 第4步: 结果验证（必做）
1. 运行代码生成结果
2. 检查结果的合理性和准确性
3. 生成可视化图表
4. 编写结果报告

### 第5步: 完成任务（必做）
1. 确保所有结果保存到`results/`目录
2. 更新本工作空间的完成状态
3. 通知主项目进行结果整合
4. 准备好论文撰写材料

## 📁 工作目录结构
```
{workspace_name}/
├── code/                   # 代码目录
│   └── {problem_id}.py    # 你的主要代码文件
├── data/                   # 数据目录
│   └── 附件{problem_id[-2:]}.xlsx  # {problem_name}的数据文件
├── results/                # 结果目录
│   ├── figures/           # 图表文件
│   ├── tables/            # 数据表格
│   └── report.md          # 结果报告
├── CLAUDE.md              # 本工作空间指导文档
└── .claude/               # 本工作空间配置
```

## 🚫 工作约束

### ✅ 允许的操作
- 修改本工作空间内的任何文件
- 使用`../../shared/common_tools/`中的通用工具
- 在`results/`目录中保存任何结果
- 阅读主项目的文档和配置
- 与主项目协调进度

### ❌ 禁止的操作
- 访问或修改其他工作空间的文件
- 修改主项目`code/`目录中的文件
- 删除或移动其他工作空间的结果
- 修改主项目的配置文件
- 修改`../../shared/`目录中的文件

## 📊 结果输出规范

### 图表格式
```python
plt.savefig('results/figures/fig_描述.png', dpi=300, bbox_inches='tight')
```

### 数据表格式
```python
df.to_csv('results/tables/table_描述.csv', index=False, encoding='utf-8')
```

### 报告格式
```python
with open('results/report.md', 'w', encoding='utf-8') as f:
    f.write('# {problem_name}结果报告\\n')
```

## 🛠️ 常用操作

### 运行代码
```bash
python code/{problem_id}.py
```

### 检查结果
```bash
ls results/figures/
ls results/tables/
cat results/report.md
```

### 使用共享工具
```python
import sys
sys.path.append('../../shared/common_tools')
from data_processing import load_data
from visualization import save_figure
```

## 📚 参考资源

### 技术规范
- **技术规范**: `../../CLAUDE.md`
- **代码规范**: 遵循PEP 8规范
- **结果规范**: 统一的文件格式和命名

### 工具库
- **数据处理**: `../../shared/common_tools/data_processing.py`
- **可视化**: `../../shared/common_tools/visualization.py`
- **模型评估**: `../../shared/common_tools/model_evaluation.py`

### 项目文档
- **协作文档**: `../../docs/CLAUDE.md`
- **项目计划**: `../../docs/PLAN.md`
- **工作区说明**: `../../README.md`

## ✅ 完成检查清单

### 代码检查
- [ ] 代码可以正常运行
- [ ] 没有明显的bug或错误
- [ ] 有清晰的注释和文档
- [ ] 遵循代码规范

### 结果检查
- [ ] 所有结果保存到`results/`目录
- [ ] 图表格式正确（PNG, 300dpi）
- [ ] 数据表格式正确（CSV, UTF-8）
- [ ] 有完整的结果报告

### 验证检查
- [ ] 结果经过充分验证
- [ ] 有合理的误差分析
- [ ] 有清晰的结论说明
- [ ] 准备好论文材料

## 🚨 常见问题

### 编码问题
```python
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
```

### 数据文件问题
```python
import os
filepath = os.path.join('data', '附件{problem_id[-2:]}.xlsx')
if not os.path.exists(filepath):
    print("数据文件不存在，请检查文件路径")
```

### 结果保存问题
确保结果目录存在：
```python
os.makedirs('results/figures', exist_ok=True)
os.makedirs('results/tables', exist_ok=True)
```

## 📞 获取帮助

### 本工作空间帮助
- 查看本工作空间CLAUDE.md
- 查看本工作空间.claude/rules.md

### 项目帮助
- 查看主项目协作文档：`../../docs/CLAUDE.md`
- 查看工作区技术规范：`../../CLAUDE.md`
- 查看脚本使用说明：`../../scripts/README.md`

---

**重要提醒**: 你只负责{problem_name}，不要处理其他问题！专注于自己的任务，完成后通知主项目整合结果。
"""

        rules_path = os.path.join(claude_dir, "rules.md")
        with open(rules_path, 'w', encoding='utf-8') as f:
            f.write(rules_content)

    def copy_data_files(self, workspace_path, problem_config):
        """复制数据文件"""
        data_files = problem_config.get('data_files', [])

        if not data_files:
            print(f"   [WARNING] 没有配置数据文件")
            return

        for data_file in data_files:
            # 尝试从主项目data目录复制
            src_path = os.path.join(self.project_path, data_file)
            if os.path.exists(src_path):
                dst_path = os.path.join(workspace_path, "data", os.path.basename(data_file))
                shutil.copy2(src_path, dst_path)
                print(f"   [OK] 数据文件已复制: {os.path.basename(data_file)}")
            else:
                print(f"   [WARNING] 数据文件不存在: {data_file}")

    def create_workspace_claude_md(self, workspace_path, problem_config):
        """创建工作空间CLAUDE.md"""
        problem_id = problem_config['id']
        problem_name = problem_config['name']
        problem_num = int(problem_id.split('_')[1])

        # 从模板复制
        template_dir = os.path.join(os.path.dirname(os.path.dirname(self.project_path)),
                                   "templates", "national_competition", "project_template",
                                   "workspace", f"problem_{problem_num:02d}")

        if os.path.exists(template_dir):
            template_file = os.path.join(template_dir, "CLAUDE.md")
            if os.path.exists(template_file):
                shutil.copy2(template_file, os.path.join(workspace_path, "CLAUDE.md"))
                print(f"   [OK] CLAUDE.md已从模板创建")
                return

        # 如果模板不存在，创建基础版本
        claude_md_content = f"""# {problem_name}工作空间 - 专用指导

## 你的任务
专注处理{problem_name}的完整建模流程

## 工作目录
- **代码文件**: `code/problem_{problem_id}.py`
- **数据文件**: `data/`
- **结果目录**: `results/`

## 重要约束
- [OK] 可以修改本工作空间内的文件
- [OK] 可以使用shared/common_tools/的通用工具
- [ERROR] 不可以访问其他工作空间
- [ERROR] 不可以修改主项目代码

## 工作流程
1. 题目分析
2. 模型建立
3. 算法实现
4. 结果验证
5. 保存结果到results/目录

## 完成检查清单
- [ ] 代码可以正常运行
- [ ] 结果保存到results/目录
- [ ] 有完整的结果报告
- [ ] 图表格式正确

---
**工作空间ID**: workspace_{problem_id}
**负责问题**: {problem_name}
**创建时间**: {datetime.now().strftime("%Y-%m-%d")}
**状态**: 进行中
"""

        claude_md_path = os.path.join(workspace_path, "CLAUDE.md")
        with open(claude_md_path, 'w', encoding='utf-8') as f:
            f.write(claude_md_content)

        print(f"   [OK] CLAUDE.md已创建")

    def create_problem_code_template(self, workspace_path, problem_config):
        """创建问题代码模板"""
        problem_id = problem_config['id']
        problem_name = problem_config['name']

        code_template = f'''# =============================================================================
# {problem_name}求解代码
# =============================================================================
# 作者：用户名
# 日期：{datetime.now().strftime("%Y年")}
# 功能：{problem_name}的完整求解过程
# =============================================================================

import sys
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 添加项目路径
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(project_root)
sys.path.append(os.path.join(project_root, 'code'))

import config
import utils

# =============================================================================
# 数据加载
# =============================================================================

def load_data():
    """
    加载数据文件

    Returns:
        DataFrame: 加载的数据
    """
    data_path = 'data/'  # 修改为实际的数据文件路径

    # 尝试不同的数据文件
    data_files = ['附件1.xlsx', '附件2.xlsx', '附件3.xlsx', '附件4.xlsx']

    for filename in data_files:
        file_path = os.path.join(data_path, filename)
        if os.path.exists(file_path):
            print(f"[OK] 加载数据文件: {{filename}}")
            return utils.load_data(file_path)

    # 尝试从主项目加载
    main_data_path = os.path.join(project_root, 'data')
    for filename in data_files:
        file_path = os.path.join(main_data_path, filename)
        if os.path.exists(file_path):
            print(f"[OK] 从主项目加载数据文件: {{filename}}")
            return utils.load_data(file_path)

    print("[ERROR] 未找到数据文件")
    return None

# =============================================================================
# 模型建立
# =============================================================================

def build_model(data):
    """
    建立数学模型

    Args:
        data: 输入数据

    Returns:
        模型参数或模型对象
    """
    print("[DATA] 建立数学模型...")

    # 在这里添加模型建立逻辑
    # 示例：
    # params = fit_model(data)
    # return params

    print("[OK] 模型建立完成")
    return None

# =============================================================================
# 算法实现
# =============================================================================

def solve_model(model_params, data):
    """
    求解模型

    Args:
        model_params: 模型参数
        data: 输入数据

    Returns:
        求解结果
    """
    print("[TOOL] 求解模型...")

    # 在这里添加求解算法逻辑
    # 示例：
    # results = run_algorithm(model_params, data)
    # return results

    print("[OK] 模型求解完成")
    return None

# =============================================================================
# 结果验证
# =============================================================================

def validate_results(results):
    """
    验证结果

    Args:
        results: 求解结果

    Returns:
        验证结果
    """
    print("[CHECK] 验证结果...")

    # 在这里添加结果验证逻辑
    # 示例：
    # validation = check_results(results)
    # return validation

    print("[OK] 结果验证完成")
    return True

# =============================================================================
# 结果输出
# =============================================================================

def save_results(results, figures):
    """
    保存结果

    Args:
        results: 结果数据
        figures: 图表对象列表
    """
    print("[SAVE] 保存结果...")

    # 确保结果目录存在
    os.makedirs('results/figures', exist_ok=True)
    os.makedirs('results/tables', exist_ok=True)

    # 保存数据表
    if results is not None:
        # 示例：保存结果表格
        # utils.save_table(results_df, 'results/tables/table1_results.csv')
        pass

    # 保存图表
    if figures:
        for i, fig in enumerate(figures):
            utils.save_figure(fig, f'results/figures/fig{{i+1}}_result.png')

    # 生成结果报告
    generate_report(results)

    print("[OK] 结果保存完成")

def generate_report(results):
    """
    生成结果报告

    Args:
        results: 结果数据
    """
    report_content = f"""# {problem_name}结果报告

## 求解概述
{problem_name}的求解过程和结果

## 求解结果
[在此处添加结果描述]

## 结果分析
[在此处添加结果分析]

## 结论
[在此处添加结论]

---
*生成时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}*
"""

    with open('results/report.md', 'w', encoding='utf-8') as f:
        f.write(report_content)

# =============================================================================
# 主函数
# =============================================================================

def main():
    """主函数"""
    print("=" * 50)
    print(f"[START] {problem_name}求解程序")
    print("=" * 50)

    # 加载数据
    data = load_data()
    if data is None:
        print("[ERROR] 数据加载失败，程序退出")
        return

    # 建立模型
    model_params = build_model(data)
    if model_params is None:
        print("[WARNING] 模型建立跳过")

    # 求解模型
    results = solve_model(model_params, data)
    if results is None:
        print("[WARNING] 模型求解跳过")

    # 验证结果
    validation = validate_results(results)
    if not validation:
        print("[WARNING] 结果验证失败")

    # 保存结果
    save_results(results, figures=[])

    print("=" * 50)
    print("[DONE] 程序执行完成")
    print("=" * 50)

if __name__ == "__main__":
    main()
'''

        code_path = os.path.join(workspace_path, "code", f"{problem_id}.py")
        with open(code_path, 'w', encoding='utf-8') as f:
            f.write(code_template)

        print(f"   [OK] 代码模板已创建: {problem_id}.py")

    def show_startup_guide(self, problems):
        """显示启动指南"""
        print("\n" + "=" * 50)
        print("[INFO] 多窗口协作启动指南")
        print("=" * 50)

        print("\n在以下4个窗口中分别打开对应的工作空间：")
        for i, problem in enumerate(problems, 1):
            problem_id = problem['id']
            problem_name = problem['name']
            workspace_name = f"workspace_{problem_id}"
            print(f"\n窗口{i}: {problem_name}")
            print(f"   路径: workspaces/{workspace_name}/")
            print(f"   命令: cd workspaces/{workspace_name}")

        print("\n" + "=" * 50)
        print("[TIP] 提示:")
        print("   1. 每个窗口专注处理一个问题的完整流程")
        print("   2. 结果保存到各工作空间的results/目录")
        print("   3. 完成后使用 merge_results.py 整合结果")
        print("   4. 定期更新主项目的进度状态")
        print("=" * 50)


def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="初始化项目的工作空间",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  python init_workspaces.py ../projects/2025_国赛_A题
  python init_workspaces.py "D:\\Ap\\Modex_on\\projects\\2025_国赛_A题"
        """
    )
    parser.add_argument("project_path", type=str,
                        help="项目路径（相对或绝对路径）")

    args = parser.parse_args()

    # 处理路径
    project_path = args.project_path
    if not os.path.isabs(project_path):
        # 转换为绝对路径
        project_path = os.path.abspath(project_path)

    # 检查项目路径
    if not os.path.exists(project_path):
        print(f"[ERROR] 项目路径不存在: {project_path}")
        exit(1)

    # 检查是否是有效的项目
    config_path = os.path.join(project_path, "project_config.yaml")
    if not os.path.exists(config_path):
        print(f"[ERROR] 无效的项目路径: {project_path}")
        print(f"   未找到 project_config.yaml 文件")
        exit(1)

    # 初始化工作空间
    initializer = WorkspaceInitializer(project_path)
    success = initializer.initialize_workspaces()

    if not success:
        exit(1)


if __name__ == "__main__":
    main()