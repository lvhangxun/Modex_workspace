#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
项目清理脚本
功能：清理项目临时文件，归档完成的项目
"""

import os
import yaml
import json
import shutil
from datetime import datetime
import argparse


class ProjectCleaner:
    def __init__(self, project_path):
        self.project_path = project_path
        self.config_path = os.path.join(project_path, "project_config.yaml")
        self.config = self.load_config()
        self.cleaned_files = []
        self.archived_files = []
        self.Kept_files = []

    def load_config(self):
        """加载项目配置"""
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        return None

    def cleanup_project(self, archive=False, keep_results=False, force=False):
        """
        清理项目

        Args:
            archive: 是否归档
            keep_results: 是否保留结果文件
            force: 是否强制清理

        Returns:
            bool: 清理是否成功
        """
        if not self.config:
            print("[ERROR] 无法加载项目配置！")
            return False

        project_info = self.config.get('project', {})
        project_name = project_info.get('name', 'Unknown')

        print("=" * 50)
        print("[TOOL] 项目清理器")
        print("=" * 50)
        print(f"[INFO] 项目路径: {self.project_path}")
        print(f"[DATA] 项目名称: {project_name}")
        print(f"[TOOL] 归档模式: {'[OK]' if archive else '[ERROR]'}")
        print(f"[SAVE] 保留结果: {'[OK]' if keep_results else '[ERROR]'}")
        print(f"[FORCE] 强制清理: {'[OK]' if force else '[ERROR]'}")
        print("=" * 50)

        if not force:
            print("\n[WARNING] 清理操作将删除临时文件和缓存")
            response = input("确认继续? (yes/no): ")
            if response.lower() not in ['yes', 'y']:
                print("[ERROR] 清理操作已取消")
                return False

        # 清理临时文件
        self.clean_temp_files()

        # 清理缓存文件
        self.clean_cache_files()

        # 清理重复文件
        self.clean_duplicate_files()

        # 清理工作空间（可选）
        if not keep_results:
            self.clean_workspaces()

        # 生成清理报告
        self.generate_cleanup_report()

        # 如果需要归档
        if archive:
            self.archive_project()

        # 更新项目状态
        if archive:
            self.update_project_status('archived')
        else:
            self.update_project_status('cleaned')

        print("=" * 50)
        print(f"[OK] 项目清理完成！")
        print(f"   清理文件: {len(self.cleaned_files)} 个")
        print(f"   归档文件: {len(self.archived_files)} 个")
        print(f"   保留文件: {len(self.Kept_files)} 个")
        print("=" * 50)

        return True

    def clean_temp_files(self):
        """清理临时文件"""
        print(f"\n[DELETE] 清理临时文件...")

        temp_patterns = [
            '*.tmp',
            '*.temp',
            '*.bak',
            '*~',
            '.DS_Store',
            'Thumbs.db',
            '*.pyc',
            '__pycache__',
            '*.log'
        ]

        cleaned_count = 0
        for root, dirs, files in os.walk(self.project_path):
            # 跳过.git和结果目录
            dirs[:] = [d for d in dirs if d not in ['.git', 'results', 'data']]

            for pattern in temp_patterns:
                if pattern.startswith('*'):
                    # 文件模式
                    for filename in files:
                        if filename.endswith(pattern[1:]) or filename == pattern[1:]:
                            file_path = os.path.join(root, filename)
                            if os.path.isfile(file_path):
                                try:
                                    os.remove(file_path)
                                    self.cleaned_files.append(file_path)
                                    cleaned_count += 1
                                except Exception as e:
                                    print(f"   [WARNING] 无法删除 {file_path}: {e}")
                else:
                    # 目录模式
                    if pattern in dirs:
                        dir_path = os.path.join(root, pattern)
                        try:
                            shutil.rmtree(dir_path)
                            self.cleaned_files.append(dir_path)
                            cleaned_count += 1
                        except Exception as e:
                            print(f"   [WARNING] 无法删除 {dir_path}: {e}")

        print(f"   [OK] 临时文件清理完成 ({cleaned_count} 个)")

    def clean_cache_files(self):
        """清理缓存文件"""
        print(f"\n[DELETE] 清理缓存文件...")

        cache_patterns = [
            '.pytest_cache',
            '.mypy_cache',
            '.coverage',
            'htmlcov',
            '*.egg-info'
        ]

        cleaned_count = 0
        for root, dirs, files in os.walk(self.project_path):
            # 跳过.git和结果目录
            dirs[:] = [d for d in dirs if d not in ['.git', 'results', 'data']]

            for pattern in cache_patterns:
                if pattern in dirs:
                    dir_path = os.path.join(root, pattern)
                    try:
                        shutil.rmtree(dir_path)
                        self.cleaned_files.append(dir_path)
                        cleaned_count += 1
                    except Exception as e:
                        print(f"   [WARNING] 无法删除 {dir_path}: {e}")

        print(f"   [OK] 缓存文件清理完成 ({cleaned_count} 个)")

    def clean_duplicate_files(self):
        """清理重复文件"""
        print(f"\n[DELETE] 清理重复文件...")

        # 检查工作空间中的重复代码文件
        workspaces_dir = os.path.join(self.project_path, "workspaces")
        if os.path.exists(workspaces_dir):
            for workspace in os.listdir(workspaces_dir):
                workspace_path = os.path.join(workspaces_dir, workspace)

                # 检查code目录中的重复文件
                code_dir = os.path.join(workspace_path, "code")
                if os.path.exists(code_dir):
                    for filename in os.listdir(code_dir):
                        if filename.endswith('.pyc'):
                            file_path = os.path.join(code_dir, filename)
                            try:
                                os.remove(file_path)
                                self.cleaned_files.append(file_path)
                            except Exception as e:
                                print(f"   [WARNING] 无法删除 {file_path}: {e}")

        print(f"   [OK] 重复文件清理完成")

    def clean_workspaces(self):
        """清理工作空间"""
        print(f"\n[DELETE] 清理工作空间...")

        workspaces_dir = os.path.join(self.project_path, "workspaces")
        if not os.path.exists(workspaces_dir):
            print(f"   [WARNING] 工作空间目录不存在")
            return

        # 保留重要的结果文件
        important_files = ['CLAUDE.md', 'report.md']
        cleaned_count = 0

        for workspace in os.listdir(workspaces_dir):
            workspace_path = os.path.join(workspaces_dir, workspace)

            # 清理工作空间中的临时文件
            for root, dirs, files in os.walk(workspace_path):
                # 跳过results目录
                dirs[:] = [d for d in dirs if d not in ['results']]

                for filename in files:
                    if filename.endswith(('.tmp', '.pyc', '.log', '.bak')):
                        file_path = os.path.join(root, filename)
                        try:
                            os.remove(file_path)
                            self.cleaned_files.append(file_path)
                            cleaned_count += 1
                        except Exception as e:
                            print(f"   [WARNING] 无法删除 {file_path}: {e}")

        print(f"   [OK] 工作空间清理完成 ({cleaned_count} 个)")

    def generate_cleanup_report(self):
        """生成清理报告"""
        print(f"\n[NOTE] 生成清理报告...")

        project_info = self.config.get('project', {})
        project_name = project_info.get('name', 'Unknown')

        report_content = f"""# {project_name} - 清理报告

## 项目信息
- **项目名称**: {project_name}
- **清理时间**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## 清理统计
- **清理文件数**: {len(self.cleaned_files)}
- **归档文件数**: {len(self.archived_files)}
- **保留文件数**: {len(self.Kept_files)}

## 清理的文件

"""

        # 添加清理文件列表
        if self.cleaned_files:
            report_content += "### 临时文件和缓存\n"
            for file_path in self.cleaned_files[:20]:  # 最多显示20个
                rel_path = os.path.relpath(file_path, self.project_path)
                report_content += f"- `{rel_path}`\n"

            if len(self.cleaned_files) > 20:
                report_content += f"- ... 还有 {len(self.cleaned_files) - 20} 个文件\n"

        report_content += """

## 保留的重要文件

"""

        # 添加保留文件列表
        important_files = [
            'project_config.yaml',
            'README.md',
            'docs/CLAUDE.md',
            'docs/PLAN.md',
            'code/config.py',
            'code/utils.py',
            'results/'
        ]

        for file_path in important_files:
            full_path = os.path.join(self.project_path, file_path)
            if os.path.exists(full_path):
                report_content += f"- [OK] `{file_path}`\n"
                self.Kept_files.append(full_path)

        report_content += """

## 建议
1. 检查清理结果是否符合预期
2. 确认重要文件都已保留
3. 如需恢复，请查看备份或版本控制

---
*生成时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}*
"""

        # 保存报告
        report_path = os.path.join(self.project_path, "cleanup_report.md")
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report_content)

        print(f"   [OK] 清理报告已生成: cleanup_report.md")

    def archive_project(self):
        """归档项目"""
        print(f"\n[ARCHIVE] 归档项目...")

        # 获取归档目录
        workspace_root = os.path.dirname(os.path.dirname(self.project_path))
        archives_dir = os.path.join(workspace_root, "shared", "archives")

        # 确定归档类型
        project_info = self.config.get('project', {})
        project_status = project_info.get('status', 'active')

        if project_status == 'completed':
            archive_dir = os.path.join(archives_dir, "completed")
        else:
            archive_dir = os.path.join(archives_dir, "abandoned")

        os.makedirs(archive_dir, exist_ok=True)

        # 创建归档文件名
        project_name = project_info.get('name', 'Unknown')
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        archive_name = f"{project_name}_{timestamp}"
        archive_path = os.path.join(archive_dir, archive_name)

        # 复制项目到归档目录
        print(f"   [DIR] 归档到: {archive_path}")
        try:
            shutil.copytree(self.project_path, archive_path)

            # 记录归档文件
            for root, dirs, files in os.walk(archive_path):
                for filename in files:
                    file_path = os.path.join(root, filename)
                    self.archived_files.append(file_path)

            print(f"   [OK] 项目归档完成")
        except Exception as e:
            print(f"   [ERROR] 归档失败: {e}")

    def update_project_status(self, new_status):
        """更新项目状态"""
        print(f"\n[CONFIG] 更新项目状态...")

        if self.config and 'project' in self.config:
            self.config['project']['status'] = new_status

            # 保存更新后的配置
            with open(self.config_path, 'w', encoding='utf-8') as f:
                yaml.dump(self.config, f, default_flow_style=False, allow_unicode=False)

            print(f"   [OK] 项目状态已更新为: {new_status}")


def main():
    parser = argparse.ArgumentParser(
        description="清理项目临时文件，归档完成的项目",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 基本清理（保留结果）
  python cleanup_project.py ../projects/2025_国赛_A题

  # 归档完成的项目
  python cleanup_project.py ../projects/2025_国赛_A题 --archive

  # 完全清理（包括结果）
  python cleanup_project.py ../projects/2025_国赛_A题 --force

  # 归档并完全清理
  python cleanup_project.py ../projects/2025_国赛_A题 --archive --force
        """
    )
    parser.add_argument("project_path", type=str,
                        help="项目路径（相对或绝对路径）")
    parser.add_argument("--archive", action="store_true",
                        help="归档项目")
    parser.add_argument("--keep-results", action="store_true",
                        help="保留结果文件")
    parser.add_argument("--force", action="store_true",
                        help="强制清理，不提示确认")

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

    # 清理项目
    cleaner = ProjectCleaner(project_path)
    success = cleaner.cleanup_project(
        archive=args.archive,
        keep_results=args.keep_results,
        force=args.force
    )

    if not success:
        exit(1)


if __name__ == "__main__":
    main()