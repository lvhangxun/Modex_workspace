#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
结果整合脚本
功能：整合各工作空间的结果，生成统一报告
"""

import os
import yaml
import json
import shutil
import pandas as pd
from datetime import datetime
import argparse


class ResultsMerger:
    def __init__(self, project_path):
        self.project_path = project_path
        self.config_path = os.path.join(project_path, "project_config.yaml")
        self.config = self.load_config()
        self.results = {}
        self.summary = {
            'merged_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'problems': {},
            'statistics': {}
        }

    def load_config(self):
        """加载项目配置"""
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        return None

    def merge_all_results(self):
        """整合所有结果"""
        if not self.config:
            print("[ERROR] 无法加载项目配置！")
            return False

        problems = self.config.get('problems', [])
        if not problems:
            print("[ERROR] 项目配置中没有找到问题配置！")
            return False

        print("=" * 50)
        print("[LINK] 结果整合器")
        print("=" * 50)
        print(f"[INFO] 项目路径: {self.project_path}")
        print(f"[DATA] 问题数量: {len(problems)}")
        print("=" * 50)

        success_count = 0
        for problem in problems:
            if self.merge_problem_results(problem):
                success_count += 1

        # 生成整合统计
        self.generate_summary_statistics()

        # 创建整合结果目录
        self.create_integrated_results()

        # 生成整合报告
        self.generate_integrated_report()

        # 更新项目配置
        self.update_project_config()

        print("=" * 50)
        if success_count == len(problems):
            print(f"[OK] 所有结果整合完成！({success_count}/{len(problems)})")
        else:
            print(f"[WARNING] 部分结果整合完成！({success_count}/{len(problems)})")
        print("=" * 50)

        return success_count > 0

    def merge_problem_results(self, problem_config):
        """整合单个问题的结果"""
        problem_id = problem_config['id']
        problem_name = problem_config['name']
        workspace_path = os.path.join(self.project_path, "workspaces", f"workspace_{problem_id}")

        print(f"\n[NOTE] 整合 {problem_name} 的结果...")

        # 检查工作空间是否存在
        if not os.path.exists(workspace_path):
            print(f"   [WARNING] 工作空间不存在: {workspace_path}")
            return False

        # 检查结果目录
        results_dir = os.path.join(workspace_path, "results")
        if not os.path.exists(results_dir):
            print(f"   [WARNING] 结果目录不存在: {results_dir}")
            return False

        # 整合图表
        figures_merged = self.merge_figures(problem_id, problem_name, results_dir)

        # 整合数据表
        tables_merged = self.merge_tables(problem_id, problem_name, results_dir)

        # 检查报告
        report_exists = self.check_report(problem_id, results_dir)

        # 保存整合信息
        self.results[problem_id] = {
            'name': problem_name,
            'figures_merged': figures_merged,
            'tables_merged': tables_merged,
            'report_exists': report_exists,
            'status': 'completed' if (figures_merged or tables_merged or report_exists) else 'empty'
        }

        if figures_merged or tables_merged or report_exists:
            print(f"   [OK] {problem_name} 结果整合完成")
            print(f"      图表: {figures_merged} 个")
            print(f"      表格: {tables_merged} 个")
            print(f"      报告: {'[OK]' if report_exists else '[ERROR]'}")
            return True
        else:
            print(f"   [WARNING] {problem_name} 没有可整合的结果")
            return False

    def merge_figures(self, problem_id, problem_name, source_dir):
        """整合图表文件"""
        figures_dir = os.path.join(source_dir, "figures")
        if not os.path.exists(figures_dir):
            return 0

        # 目标目录
        target_dir = os.path.join(self.project_path, "results", "integrated", "figures")
        os.makedirs(target_dir, exist_ok=True)

        # 复制图表文件
        count = 0
        for filename in os.listdir(figures_dir):
            if filename.endswith(('.png', '.jpg', '.jpeg', '.pdf', '.svg')):
                src_path = os.path.join(figures_dir, filename)
                # 添加问题前缀
                new_filename = f"{problem_id}_{filename}"
                dst_path = os.path.join(target_dir, new_filename)

                shutil.copy2(src_path, dst_path)
                count += 1

        return count

    def merge_tables(self, problem_id, problem_name, source_dir):
        """整合数据表文件"""
        tables_dir = os.path.join(source_dir, "tables")
        if not os.path.exists(tables_dir):
            return 0

        # 目标目录
        target_dir = os.path.join(self.project_path, "results", "integrated", "tables")
        os.makedirs(target_dir, exist_ok=True)

        # 复制表格文件
        count = 0
        for filename in os.listdir(tables_dir):
            if filename.endswith(('.csv', '.xlsx', '.xls')):
                src_path = os.path.join(tables_dir, filename)
                # 添加问题前缀
                new_filename = f"{problem_id}_{filename}"
                dst_path = os.path.join(target_dir, new_filename)

                shutil.copy2(src_path, dst_path)
                count += 1

        return count

    def check_report(self, problem_id, source_dir):
        """检查报告文件"""
        report_files = ['report.md', 'README.md', 'results.md']

        for filename in report_files:
            report_path = os.path.join(source_dir, filename)
            if os.path.exists(report_path):
                return True

        return False

    def generate_summary_statistics(self):
        """生成整合统计信息"""
        total_figures = sum(result['figures_merged'] for result in self.results.values())
        total_tables = sum(result['tables_merged'] for result in self.results.values())
        total_reports = sum(1 for result in self.results.values() if result['report_exists'])

        completed_problems = sum(1 for result in self.results.values() if result['status'] == 'completed')

        self.summary['statistics'] = {
            'total_figures': total_figures,
            'total_tables': total_tables,
            'total_reports': total_reports,
            'completed_problems': completed_problems,
            'total_problems': len(self.results)
        }

    def create_integrated_results(self):
        """创建整合结果目录"""
        print(f"\n[DIR] 创建整合结果目录...")

        integrated_dir = os.path.join(self.project_path, "results", "integrated")
        os.makedirs(integrated_dir, exist_ok=True)

        # 创建子目录
        os.makedirs(os.path.join(integrated_dir, "figures"), exist_ok=True)
        os.makedirs(os.path.join(integrated_dir, "tables"), exist_ok=True)

        print(f"   [OK] 整合结果目录已创建")

    def generate_integrated_report(self):
        """生成整合报告"""
        print(f"\n[NOTE] 生成整合报告...")

        project_info = self.config.get('project', {})
        project_name = project_info.get('name', 'Unknown')

        # 生成Markdown报告
        report_content = f"""# {project_name} - 结果整合报告

## 项目信息
- **项目名称**: {project_name}
- **竞赛类型**: {project_info.get('competition', 'Unknown')}
- **年份**: {project_info.get('year', 'Unknown')}
- **题目编号**: {project_info.get('problem_letter', 'Unknown')}
- **整合时间**: {self.summary['merged_at']}

## 整合统计
- **总问题数**: {self.summary['statistics']['total_problems']}
- **已完成问题**: {self.summary['statistics']['completed_problems']}
- **整合图表数**: {self.summary['statistics']['total_figures']}
- **整合表格数**: {self.summary['statistics']['total_tables']}
- **整合报告数**: {self.summary['statistics']['total_reports']}

## 各问题整合情况

"""

        for problem_id, result in self.results.items():
            status_emoji = "[OK]" if result['status'] == 'completed' else "[WARNING]"
            report_content += f"""
### {result['name']} {status_emoji}

- **状态**: {result['status']}
- **整合图表**: {result['figures_merged']} 个
- **整合表格**: {result['tables_merged']} 个
- **结果报告**: {'[OK]' if result['report_exists'] else '[ERROR]'}

"""

        # 添加文件列表
        report_content += """
## 整合文件列表

### 图表文件
"""

        figures_dir = os.path.join(self.project_path, "results", "integrated", "figures")
        if os.path.exists(figures_dir):
            figures = os.listdir(figures_dir)
            if figures:
                for figure in sorted(figures):
                    report_content += f"- `figures/{figure}`\n"
            else:
                report_content += "*暂无图表文件*\n"
        else:
            report_content += "*暂无图表文件*\n"

        report_content += """

### 表格文件
"""

        tables_dir = os.path.join(self.project_path, "results", "integrated", "tables")
        if os.path.exists(tables_dir):
            tables = os.listdir(tables_dir)
            if tables:
                for table in sorted(tables):
                    report_content += f"- `tables/{table}`\n"
            else:
                report_content += "*暂无表格文件*\n"
        else:
            report_content += "*暂无表格文件*\n"

        report_content += """

## 使用说明

### 查看图表
所有整合的图表都保存在 `results/integrated/figures/` 目录中。

### 查看数据表
所有整合的数据表都保存在 `results/integrated/tables/` 目录中。

### 论文使用
这些结果可以直接用于论文撰写：
1. 图表可以直接插入论文
2. 数据表可以转换为论文需要的格式
3. 各问题的详细结果请查看对应的工作空间

## 下一步
1. 检查整合结果的完整性
2. 验证结果的准确性
3. 准备论文撰写材料
4. 使用 `cleanup_project.py` 清理临时文件

---
*生成时间: {self.summary['merged_at']}*
"""

        # 保存报告
        report_path = os.path.join(self.project_path, "results", "integrated", "merge_report.md")
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report_content)

        print(f"   [OK] 整合报告已生成: merge_report.md")

        # 同时保存JSON格式的统计信息
        stats_path = os.path.join(self.project_path, "results", "integrated", "merge_stats.json")
        with open(stats_path, 'w', encoding='utf-8') as f:
            json.dump({
                'summary': self.summary,
                'results': self.results
            }, f, indent=2, ensure_ascii=False)

        print(f"   [OK] 统计信息已保存: merge_stats.json")

    def update_project_config(self):
        """更新项目配置"""
        print(f"\n[CONFIG] 更新项目配置...")

        # 更新问题状态
        for problem_id, result in self.results.items():
            for problem in self.config['problems']:
                if problem['id'] == problem_id:
                    if result['status'] == 'completed':
                        problem['status'] = 'completed'
                    break

        # 保存更新后的配置
        with open(self.config_path, 'w', encoding='utf-8') as f:
            yaml.dump(self.config, f, default_flow_style=False, allow_unicode=False)

        print(f"   [OK] 项目配置已更新")


def main():
    parser = argparse.ArgumentParser(
        description="整合项目的结果",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 在项目目录中运行
  cd projects/2025_国赛_A题
  python ../../scripts/merge_results.py

  # 指定项目路径
  python merge_results.py ../projects/2025_国赛_A题

  # 使用绝对路径
  python merge_results.py "D:\\Ap\\Modex_on\\projects\\2025_国赛_A题"
        """
    )
    parser.add_argument("project_path", type=str, nargs='?',
                        default=".",
                        help="项目路径（相对或绝对路径，默认为当前目录）")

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

    # 整合结果
    merger = ResultsMerger(project_path)
    success = merger.merge_all_results()

    if not success:
        print("\n[WARNING] 没有整合到任何结果")
        exit(1)


if __name__ == "__main__":
    main()