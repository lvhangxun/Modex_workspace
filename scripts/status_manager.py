#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
状态管理系统
提供项目状态检测、修复、跟踪等功能
"""

import os
import yaml
import json
from datetime import datetime
from typing import Dict, List, Any, Optional
from pathlib import Path


class StatusManager:
    """状态管理器"""

    def __init__(self, project_path: str):
        """
        初始化状态管理器

        Args:
            project_path: 项目路径
        """
        self.project_path = project_path
        self.config_path = os.path.join(project_path, "project_config.yaml")
        self.status_file = os.path.join(project_path, ".status.json")
        self.config = self.load_config()
        self.status_data = self.load_status_data()

    def load_config(self) -> Optional[Dict]:
        """加载项目配置"""
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        return None

    def load_status_data(self) -> Dict:
        """加载状态数据"""
        if os.path.exists(self.status_file):
            with open(self.status_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            'last_check': None,
            'check_history': [],
            'issues_found': [],
            'auto_fixes': []
        }

    def save_status_data(self) -> bool:
        """保存状态数据"""
        try:
            with open(self.status_file, 'w', encoding='utf-8') as f:
                json.dump(self.status_data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"[ERROR] 保存状态数据失败: {e}")
            return False

    def detect_status_issues(self) -> List[Dict[str, Any]]:
        """
        检测状态问题

        Returns:
            List[Dict]: 发现的问题列表
        """
        issues = []

        if not self.config:
            issues.append({
                'type': 'config_missing',
                'severity': 'critical',
                'description': '项目配置文件不存在'
            })
            return issues

        # 检查项目状态
        project_status = self.config.get('project', {}).get('status', 'unknown')
        if project_status == 'cleaned':
            issues.append({
                'type': 'invalid_project_status',
                'severity': 'warning',
                'description': f'项目状态为 {project_status}，可能不是正确的状态',
                'suggested_status': 'active'
            })

        # 检查问题状态一致性
        problems = self.config.get('problems', [])
        for problem in problems:
            problem_id = problem['id']
            problem_status = problem.get('status', 'unknown')
            workspace_path = os.path.join(self.project_path, problem['workspace'])

            # 检查工作空间是否存在
            if not os.path.exists(workspace_path):
                issues.append({
                    'type': 'workspace_missing',
                    'severity': 'error',
                    'problem_id': problem_id,
                    'description': f'工作空间不存在: {workspace_path}'
                })
                continue

            # 检查结果目录
            results_dir = os.path.join(workspace_path, 'results')
            has_results = os.path.exists(results_dir) and any(os.listdir(results_dir)) if os.path.exists(results_dir) else False

            # 检查代码文件
            code_file = os.path.join(workspace_path, 'code', f'{problem_id}.py')
            has_code = os.path.exists(code_file)

            # 状态一致性检查
            if problem_status == 'completed' and not has_results:
                issues.append({
                    'type': 'status_inconsistency',
                    'severity': 'warning',
                    'problem_id': problem_id,
                    'description': f'{problem_id} 状态为completed但没有结果文件',
                    'suggested_status': 'in_progress'
                })

            if problem_status == 'pending' and (has_code or has_results):
                suggested_status = 'completed' if has_results else 'in_progress'
                issues.append({
                    'type': 'status_inconsistency',
                    'severity': 'warning',
                    'problem_id': problem_id,
                    'description': f'{problem_id} 状态为pending但已有工作进展',
                    'current_status': problem_status,
                    'has_code': has_code,
                    'has_results': has_results,
                    'suggested_status': suggested_status
                })

            # 检查数据文件
            data_files = problem.get('data_files', [])
            for data_file in data_files:
                data_path = os.path.join(self.project_path, data_file)
                workspace_data_path = os.path.join(workspace_path, 'data', os.path.basename(data_file))

                if not os.path.exists(data_path) and not os.path.exists(workspace_data_path):
                    issues.append({
                        'type': 'data_file_missing',
                        'severity': 'warning',
                        'problem_id': problem_id,
                        'description': f'数据文件不存在: {data_file}'
                    })

        return issues

    def update_problem_status(self, problem_id: str, status: str,
                             progress: int = 0) -> bool:
        """
        更新单个问题的状态

        Args:
            problem_id: 问题ID
            status: 新状态
            progress: 进度百分比 (0-100)

        Returns:
            bool: 是否更新成功
        """
        if not self.config:
            print("[ERROR] 无法加载项目配置")
            return False

        # 查找并更新问题状态
        for problem in self.config['problems']:
            if problem['id'] == problem_id:
                old_status = problem['status']
                problem['status'] = status
                problem['progress'] = progress
                problem['last_updated'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                print(f"[UPDATE] {problem_id} 状态更新: {old_status} -> {status}")
                return True

        print(f"[ERROR] 未找到问题: {problem_id}")
        return False

    def get_project_progress(self) -> Dict[str, Any]:
        """
        获取项目整体进度

        Returns:
            Dict: 项目进度信息
        """
        if not self.config:
            return {'error': '无法加载项目配置'}

        problems = self.config.get('problems', [])

        total = len(problems)
        completed = sum(1 for p in problems if p.get('status') == 'completed')
        in_progress = sum(1 for p in problems if p.get('status') == 'in_progress')
        pending = sum(1 for p in problems if p.get('status') == 'pending')

        progress_percentage = (completed / total * 100) if total > 0 else 0

        return {
            'total_problems': total,
            'completed': completed,
            'in_progress': in_progress,
            'pending': pending,
            'progress_percentage': round(progress_percentage, 2),
            'project_status': self.config.get('project', {}).get('status', 'unknown'),
            'last_updated': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

    def detect_inconsistencies(self) -> List[Dict[str, Any]]:
        """
        检测状态不一致

        Returns:
            List[Dict]: 不一致问题列表
        """
        return self.detect_status_issues()

    def auto_fix_status(self) -> Dict[str, Any]:
        """
        自动修复状态问题

        Returns:
            Dict: 修复结果
        """
        fix_results = {
            'fixed': 0,
            'skipped': 0,
            'failed': 0,
            'details': []
        }

        if not self.config:
            fix_results['failed'] = 1
            fix_results['details'].append({'error': '无法加载项目配置'})
            return fix_results

        # 检测问题
        issues = self.detect_status_issues()

        for issue in issues:
            issue_type = issue['type']

            # 修复项目状态
            if issue_type == 'invalid_project_status':
                suggested = issue.get('suggested_status', 'active')
                self.config['project']['status'] = suggested
                fix_results['fixed'] += 1
                fix_results['details'].append({
                    'issue': issue_type,
                    'action': f'项目状态更新为 {suggested}'
                })

            # 修复问题状态不一致
            elif issue_type == 'status_inconsistency':
                problem_id = issue['problem_id']
                suggested = issue.get('suggested_status', 'in_progress')

                if self.update_problem_status(problem_id, suggested):
                    fix_results['fixed'] += 1
                    fix_results['details'].append({
                        'issue': issue_type,
                        'problem_id': problem_id,
                        'action': f'状态更新为 {suggested}'
                    })
                else:
                    fix_results['failed'] += 1

            # 跳过无法自动修复的问题
            else:
                fix_results['skipped'] += 1
                fix_results['details'].append({
                    'issue': issue_type,
                    'action': '跳过（需要手动处理）'
                })

        # 保存修复后的配置
        if fix_results['fixed'] > 0:
            self.save_config()

        # 记录到状态数据
        self.status_data['auto_fixes'].append({
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'fixes': fix_results
        })
        self.save_status_data()

        return fix_results

    def save_config(self) -> bool:
        """保存项目配置"""
        try:
            with open(self.config_path, 'w', encoding='utf-8') as f:
                yaml.dump(self.config, f, default_flow_style=False, allow_unicode=False)
            print(f"[SAVE] 项目配置已更新")
            return True
        except Exception as e:
            print(f"[ERROR] 保存项目配置失败: {e}")
            return False

    def generate_status_report(self) -> str:
        """
        生成状态报告

        Returns:
            str: 状态报告文本
        """
        progress = self.get_project_progress()
        issues = self.detect_status_issues()

        report = f"""
# 项目状态报告

## 项目基本信息
- **项目名称**: {self.config.get('project', {}).get('name', 'Unknown')}
- **项目状态**: {progress['project_status']}
- **检查时间**: {progress['last_updated']}

## 整体进度
- **总问题数**: {progress['total_problems']}
- **已完成**: {progress['completed']} ✅
- **进行中**: {progress['in_progress']} 🔄
- **待开始**: {progress['pending']} ⏳
- **完成百分比**: {progress['progress_percentage']}%

## 各问题状态
"""

        for problem in self.config.get('problems', []):
            status_icon = {
                'completed': '[DONE]',
                'in_progress': '[PROGRESS]',
                'pending': '[PENDING]'
            }.get(problem.get('status', 'pending'), '[UNKNOWN]')

            report += f"""
### {problem['name']} {status_icon}
- **状态**: {problem.get('status', 'unknown')}
- **工作空间**: {problem['workspace']}
"""

            if problem.get('progress'):
                report += f"- **进度**: {problem['progress']}%\n"

            if problem.get('last_updated'):
                report += f"- **最后更新**: {problem['last_updated']}\n"

        # 添加问题部分
        if issues:
            report += "\n## 发现的问题\n\n"
            for i, issue in enumerate(issues, 1):
                severity_icon = {
                    'critical': '🚨',
                    'error': '❌',
                    'warning': '⚠️',
                    'info': 'ℹ️'
                }.get(issue['severity'], '•')

                report += f"{i}. {severity_icon} **{issue['type']}**: {issue['description']}\n"

                if 'suggested_status' in issue:
                    report += f"   - 建议: 状态更新为 `{issue['suggested_status']}`\n"

                if 'problem_id' in issue:
                    report += f"   - 问题ID: {issue['problem_id']}\n"

                report += "\n"
        else:
            report += "\n## 发现的问题\n✅ 未发现状态问题\n"

        # 添加修复建议
        if issues:
            report += "## 修复建议\n\n"
            report += "运行自动修复:\n```bash\npython ../../scripts/status_manager.py --auto-fix\n```\n\n"

        return report

    def save_status_report(self, filepath: Optional[str] = None) -> str:
        """
        保存状态报告

        Args:
            filepath: 保存路径，默认为项目目录下的status_report.md

        Returns:
            str: 保存的文件路径
        """
        if filepath is None:
            filepath = os.path.join(self.project_path, 'status_report.md')

        report = self.generate_status_report()

        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(report)

            print(f"[SAVE] 状态报告已保存: {filepath}")
            return filepath
        except Exception as e:
            print(f"[ERROR] 保存状态报告失败: {e}")
            return None

    def run_status_check(self) -> Dict[str, Any]:
        """
        运行完整的状态检查

        Returns:
            Dict: 检查结果
        """
        print("=" * 50)
        print("[CHECK] 开始状态检查")
        print("=" * 50)

        # 检测问题
        issues = self.detect_status_issues()

        # 获取进度
        progress = self.get_project_progress()

        # 记录检查历史
        check_record = {
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'issues_found': len(issues),
            'progress': progress
        }

        self.status_data['last_check'] = check_record['timestamp']
        self.status_data['check_history'].append(check_record)
        self.status_data['issues_found'] = issues

        # 显示结果
        print(f"\n[INFO] 项目进度: {progress['progress_percentage']}%")
        print(f"       已完成: {progress['completed']}/{progress['total_problems']}")
        print(f"       进行中: {progress['in_progress']}")
        print(f"       待开始: {progress['pending']}")

        if issues:
            print(f"\n[WARNING] Found {len(issues)} issues:")
            for i, issue in enumerate(issues, 1):
                severity = issue['severity']
                icon = {'critical': '[CRITICAL]', 'error': '[ERROR]', 'warning': '[WARNING]'}.get(severity, '[INFO]')
                print(f"  {i}. {icon} {issue['description']}")
        else:
            print(f"\n[OK] No status issues found")

        # 保存状态数据
        self.save_status_data()

        print("=" * 50)

        return {
            'progress': progress,
            'issues': issues,
            'check_record': check_record
        }

    def interactive_fix(self) -> None:
        """交互式修复"""
        issues = self.detect_status_issues()

        if not issues:
            print("[INFO] 没有需要修复的问题")
            return

        print(f"\n[FOUND] 发现 {len(issues)} 个问题需要修复:\n")

        for i, issue in enumerate(issues, 1):
            severity = issue['severity']
            icon = {'critical': '🚨', 'error': '❌', 'warning': '⚠️'}.get(severity, '•')
            print(f"{i}. {icon} [{severity.upper()}] {issue['description']}")

            if 'suggested_status' in issue:
                print(f"   建议修复: 状态更新为 '{issue['suggested_status']}'")

        print("\n[FIX] 开始自动修复...")

        fix_results = self.auto_fix_status()

        print(f"\n[RESULT] 修复完成:")
        print(f"  修复成功: {fix_results['fixed']}")
        print(f"  跳过修复: {fix_results['skipped']}")
        print(f"  修复失败: {fix_results['failed']}")

        if fix_results['details']:
            print("\n[DETAILS] 修复详情:")
            for detail in fix_results['details']:
                print(f"  - {detail}")


def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="项目状态管理工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 检查状态（在项目目录中）
  python status_manager.py

  # 检查状态并生成报告
  python status_manager.py --report

  # 自动修复状态问题
  python status_manager.py --auto-fix

  # 交互式修复
  python status_manager.py --interactive

  # 查看项目进度
  python status_manager.py --progress
        """
    )

    parser.add_argument("--project-path", type=str, default=".",
                       help="项目路径（默认为当前目录）")
    parser.add_argument("--report", action="store_true",
                       help="生成状态报告")
    parser.add_argument("--auto-fix", action="store_true",
                       help="自动修复状态问题")
    parser.add_argument("--interactive", action="store_true",
                       help="交互式修复")
    parser.add_argument("--progress", action="store_true",
                       help="只显示项目进度")

    args = parser.parse_args()

    # 处理路径
    project_path = args.project_path
    if not os.path.isabs(project_path):
        project_path = os.path.abspath(project_path)

    # 检查项目路径
    if not os.path.exists(project_path):
        print(f"[ERROR] 项目路径不存在: {project_path}")
        exit(1)

    config_path = os.path.join(project_path, "project_config.yaml")
    if not os.path.exists(config_path):
        print(f"[ERROR] 无效的项目路径: {project_path}")
        print(f"   未找到 project_config.yaml 文件")
        exit(1)

    # 创建状态管理器
    manager = StatusManager(project_path)

    # 执行相应操作
    if args.progress:
        progress = manager.get_project_progress()
        print(f"项目进度: {progress['progress_percentage']}%")
        print(f"已完成: {progress['completed']}/{progress['total_problems']}")
        print(f"进行中: {progress['in_progress']}")
        print(f"待开始: {progress['pending']}")

    elif args.auto_fix:
        print("[AUTO-FIX] 自动修复模式")
        fix_results = manager.auto_fix_status()
        print(f"\n修复结果: 成功 {fix_results['fixed']}, 跳过 {fix_results['skipped']}, 失败 {fix_results['failed']}")

    elif args.interactive:
        manager.run_status_check()
        manager.interactive_fix()

    elif args.report:
        manager.run_status_check()
        report_path = manager.save_status_report()
        print(f"\n[REPORT] 状态报告已生成: {report_path}")

    else:
        # 默认：运行状态检查
        manager.run_status_check()

        # 如果发现问题，提示修复
        issues = manager.detect_status_issues()
        if issues:
            print(f"\n[TIP] 发现 {len(issues)} 个问题，运行以下命令修复:")
            print(f"      python {os.path.basename(__file__)} --auto-fix")


if __name__ == "__main__":
    main()