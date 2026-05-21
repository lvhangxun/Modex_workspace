#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
备份管理系统
提供项目数据备份、恢复、清理等功能，确保数据安全
"""

import os
import shutil
import json
import tarfile
import zipfile
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from pathlib import Path
import hashlib


class BackupManager:
    """备份管理器"""

    def __init__(self, project_path: str, backup_root: Optional[str] = None):
        """
        初始化备份管理器

        Args:
            project_path: 项目路径
            backup_root: 备份根目录，默认为项目目录下的backups/
        """
        self.project_path = project_path
        self.project_name = os.path.basename(project_path)

        if backup_root is None:
            backup_root = os.path.join(project_path, 'backups')

        self.backup_root = backup_root
        self.backup_config_file = os.path.join(self.backup_root, 'backup_config.json')
        self.backup_history_file = os.path.join(self.backup_root, 'backup_history.json')

        # 确保备份目录存在
        os.makedirs(self.backup_root, exist_ok=True)

        # 加载配置和历史
        self.config = self.load_config()
        self.history = self.load_history()

    def load_config(self) -> Dict:
        """加载备份配置"""
        if os.path.exists(self.backup_config_file):
            with open(self.backup_config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return self.get_default_config()

    def get_default_config(self) -> Dict:
        """获取默认配置"""
        return {
            'auto_backup_enabled': True,
            'backup_interval': 3600,  # 秒
            'max_backups': 10,
            'compression': 'zip',
            'include_patterns': [
                '*.py', '*.md', '*.yaml', '*.json',
                '*.xlsx', '*.csv', '*.txt', '*.png', '*.jpg', '*.pdf'
            ],
            'exclude_patterns': [
                '*.pyc', '__pycache__', '.git', '.idea',
                '*.tmp', '*.bak', 'backups/*', 'results/*'
            ],
            'backup_on_change': False,
            'last_backup': None
        }

    def save_config(self) -> bool:
        """保存备份配置"""
        try:
            with open(self.backup_config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"[ERROR] 保存备份配置失败: {e}")
            return False

    def load_history(self) -> List[Dict]:
        """加载备份历史"""
        if os.path.exists(self.backup_history_file):
            with open(self.backup_history_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []

    def save_history(self) -> bool:
        """保存备份历史"""
        try:
            with open(self.backup_history_file, 'w', encoding='utf-8') as f:
                json.dump(self.history, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"[ERROR] 保存备份历史失败: {e}")
            return False

    def create_backup(self, backup_type: str = 'manual',
                     description: str = '',
                     compress: bool = True) -> Optional[str]:
        """
        创建备份

        Args:
            backup_type: 备份类型 ('manual', 'auto', 'pre_cleanup', 'pre_commit')
            description: 备份描述
            compress: 是否压缩

        Returns:
            str: 备份文件路径，失败返回None
        """
        try:
            timestamp = datetime.now()
            timestamp_str = timestamp.strftime('%Y%m%d_%H%M%S')

            # 生成备份文件名
            if compress:
                ext = '.zip' if self.config['compression'] == 'zip' else '.tar.gz'
                backup_filename = f"{self.project_name}_{backup_type}_{timestamp_str}{ext}"
            else:
                backup_filename = f"{self.project_name}_{backup_type}_{timestamp_str}"

            backup_path = os.path.join(self.backup_root, backup_filename)

            print(f"[BACKUP] 开始创建备份: {backup_filename}")

            # 计算项目文件哈希
            project_hash = self.calculate_project_hash()

            # 收集要备份的文件
            files_to_backup = self.collect_backup_files()

            if not files_to_backup:
                print("[WARNING] 没有找到需要备份的文件")
                print(f"[DEBUG] 项目路径: {self.project_path}")
                print(f"[DEBUG] 备份根目录: {self.backup_root}")

                # 调试：列出一些文件看看
                debug_files = []
                for root, dirs, filenames in os.walk(self.project_path):
                    for filename in filenames[:3]:  # 只看前3个文件
                        file_path = os.path.join(root, filename)
                        relative_path = os.path.relpath(file_path, self.project_path)
                        debug_files.append((relative_path, self.should_include_file(relative_path)))

                    if debug_files:  # 只看第一个目录
                        break

                if debug_files:
                    print(f"[DEBUG] 文件检查示例:")
                    for rel_path, should_include in debug_files[:5]:
                        print(f"  {rel_path}: {should_include}")

                return None

            # 创建备份
            if compress and self.config['compression'] == 'zip':
                self.create_zip_backup(backup_path, files_to_backup)
            elif compress and self.config['compression'] == 'tar':
                self.create_tar_backup(backup_path, files_to_backup)
            else:
                # 不压缩，直接复制
                self.create_directory_backup(backup_path, files_to_backup)

            # 计算备份文件信息
            backup_size = os.path.getsize(backup_path) if os.path.exists(backup_path) else 0
            backup_hash = self.calculate_file_hash(backup_path)

            # 记录备份信息
            backup_info = {
                'filename': backup_filename,
                'path': backup_path,
                'type': backup_type,
                'description': description,
                'timestamp': timestamp.isoformat(),
                'project_hash': project_hash,
                'backup_hash': backup_hash,
                'size': backup_size,
                'size_human': self.format_size(backup_size),
                'file_count': len(files_to_backup),
                'compression': self.config['compression'] if compress else 'none'
            }

            # 添加到历史记录
            self.history.append(backup_info)
            self.save_history()

            # 更新配置
            self.config['last_backup'] = timestamp.isoformat()
            self.save_config()

            # 清理旧备份
            self.cleanup_old_backups()

            print(f"[OK] 备份创建成功: {backup_filename}")
            print(f"     文件数: {len(files_to_backup)}")
            print(f"     大小: {backup_info['size_human']}")

            return backup_path

        except Exception as e:
            print(f"[ERROR] 备份创建失败: {e}")
            return None

    def collect_backup_files(self) -> List[str]:
        """收集需要备份的文件"""
        files = []

        for root, dirs, filenames in os.walk(self.project_path):
            # 跳过备份目录
            if 'backups' in root or '.git' in root:
                continue

            # 跳过排除的目录
            dirs[:] = [d for d in dirs if d not in ['backups', '.git', '__pycache__', '.idea']]

            for filename in filenames:
                file_path = os.path.join(root, filename)
                relative_path = os.path.relpath(file_path, self.project_path)

                # 检查是否应该包含
                should_include = self.should_include_file(relative_path)
                if should_include:
                    files.append(file_path)
                elif 'DEBUG' in os.environ:  # 调试模式
                    print(f"[DEBUG] 文件被排除: {relative_path}")

        return files

    def should_include_file(self, relative_path: str) -> bool:
        """检查文件是否应该被包含在备份中"""
        # 先检查排除模式
        exclude_extensions = ['.pyc', '.tmp', '.bak']
        exclude_dirs = ['backups', '.git', '__pycache__', '.idea', 'results']

        # 检查排除扩展名
        for ext in exclude_extensions:
            if relative_path.endswith(ext):
                return False

        # 检查排除目录
        for dir_name in exclude_dirs:
            if relative_path.startswith(dir_name + '/') or relative_path.startswith(dir_name + '\\'):
                return False

        # 检查包含模式（简化版本）
        include_extensions = ['.py', '.md', '.yaml', '.json', '.xlsx', '.csv', '.txt', '.png', '.jpg', '.pdf']
        for ext in include_extensions:
            if relative_path.endswith(ext):
                return True

        return False

    def create_zip_backup(self, backup_path: str, files: List[str]) -> None:
        """创建ZIP格式备份"""
        with zipfile.ZipFile(backup_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for file_path in files:
                arcname = os.path.relpath(file_path, self.project_path)
                zipf.write(file_path, arcname)

    def create_tar_backup(self, backup_path: str, files: List[str]) -> None:
        """创建TAR格式备份"""
        with tarfile.open(backup_path, 'w:gz') as tar:
            for file_path in files:
                arcname = os.path.relpath(file_path, self.project_path)
                tar.add(file_path, arcname=arcname)

    def create_directory_backup(self, backup_path: str, files: List[str]) -> None:
        """创建目录格式备份（不压缩）"""
        # 创建备份目录
        os.makedirs(backup_path, exist_ok=True)

        for file_path in files:
            # 保持相对路径结构
            relative_path = os.path.relpath(file_path, self.project_path)
            dest_path = os.path.join(backup_path, relative_path)
            os.makedirs(os.path.dirname(dest_path), exist_ok=True)
            shutil.copy2(file_path, dest_path)

    def restore_backup(self, backup_id: str,
                      restore_target: Optional[str] = None,
                      overwrite: bool = False) -> bool:
        """
        恢复备份

        Args:
            backup_id: 备份ID（文件名或时间戳）
            restore_target: 恢复目标路径，默认为原项目路径
            overwrite: 是否覆盖已存在的文件

        Returns:
            bool: 是否恢复成功
        """
        try:
            # 查找备份
            backup_info = self.find_backup(backup_id)
            if not backup_info:
                print(f"[ERROR] 未找到备份: {backup_id}")
                return False

            backup_path = backup_info['path']

            if not os.path.exists(backup_path):
                print(f"[ERROR] 备份文件不存在: {backup_path}")
                return False

            if restore_target is None:
                restore_target = self.project_path

            print(f"[RESTORE] 开始恢复备份: {backup_info['filename']}")

            # 确定恢复方式
            if backup_path.endswith('.zip'):
                success = self.restore_zip_backup(backup_path, restore_target, overwrite)
            elif backup_path.endswith('.tar.gz'):
                success = self.restore_tar_backup(backup_path, restore_target, overwrite)
            else:
                success = self.restore_directory_backup(backup_path, restore_target, overwrite)

            if success:
                print(f"[OK] 备份恢复成功")
                # 记录恢复操作
                backup_info['restored'] = True
                backup_info['restored_at'] = datetime.now().isoformat()
                backup_info['restored_to'] = restore_target
                self.save_history()

            return success

        except Exception as e:
            print(f"[ERROR] 备份恢复失败: {e}")
            return False

    def restore_zip_backup(self, backup_path: str,
                          restore_target: str,
                          overwrite: bool) -> bool:
        """恢复ZIP备份"""
        with zipfile.ZipFile(backup_path, 'r') as zipf:
            for member in zipf.namelist():
                # 跳过目录
                if member.endswith('/'):
                    continue

                target_path = os.path.join(restore_target, member)

                # 检查文件是否已存在
                if os.path.exists(target_path) and not overwrite:
                    print(f"[SKIP] 文件已存在: {member}")
                    continue

                # 确保目标目录存在
                os.makedirs(os.path.dirname(target_path), exist_ok=True)

                # 提取文件
                with zipf.open(member) as source, open(target_path, 'wb') as target:
                    shutil.copyfileobj(source, target)

        return True

    def restore_tar_backup(self, backup_path: str,
                          restore_target: str,
                          overwrite: bool) -> bool:
        """恢复TAR备份"""
        with tarfile.open(backup_path, 'r:gz') as tar:
            for member in tar.getmembers():
                if member.isdir():
                    continue

                target_path = os.path.join(restore_target, member.name)

                if os.path.exists(target_path) and not overwrite:
                    print(f"[SKIP] 文件已存在: {member.name}")
                    continue

                os.makedirs(os.path.dirname(target_path), exist_ok=True)

                with tar.extractfile(member) as source, open(target_path, 'wb') as target:
                    shutil.copyfileobj(source, target)

        return True

    def restore_directory_backup(self, backup_path: str,
                                restore_target: str,
                                overwrite: bool) -> bool:
        """恢复目录备份"""
        for root, dirs, files in os.walk(backup_path):
            relative_path = os.path.relpath(root, backup_path)
            target_dir = os.path.join(restore_target, relative_path)

            os.makedirs(target_dir, exist_ok=True)

            for filename in files:
                source_file = os.path.join(root, filename)
                target_file = os.path.join(target_dir, filename)

                if os.path.exists(target_file) and not overwrite:
                    print(f"[SKIP] 文件已存在: {filename}")
                    continue

                shutil.copy2(source_file, target_file)

        return True

    def find_backup(self, backup_id: str) -> Optional[Dict]:
        """查找备份"""
        # 尝试通过文件名查找
        for backup_info in reversed(self.history):
            if backup_id in backup_info['filename']:
                return backup_info

        # 尝试通过时间戳查找
        try:
            backup_datetime = datetime.strptime(backup_id, '%Y%m%d_%H%M%S')
            backup_timestamp = backup_datetime.isoformat()

            for backup_info in reversed(self.history):
                if backup_timestamp in backup_info['timestamp']:
                    return backup_info
        except ValueError:
            pass

        return None

    def list_backups(self, limit: int = 10) -> List[Dict]:
        """
        列出备份

        Args:
            limit: 显示数量限制

        Returns:
            List[Dict]: 备份列表
        """
        backups = sorted(self.history, key=lambda x: x['timestamp'], reverse=True)
        return backups[:limit]

    def cleanup_old_backups(self) -> int:
        """清理旧备份"""
        max_backups = self.config.get('max_backups', 10)

        if len(self.history) <= max_backups:
            return 0

        # 按时间排序，保留最新的
        backups_to_keep = sorted(self.history, key=lambda x: x['timestamp'], reverse=True)[:max_backups]
        backups_to_remove = [b for b in self.history if b not in backups_to_keep]

        removed_count = 0

        for backup_info in backups_to_remove:
            backup_path = backup_info['path']

            if os.path.exists(backup_path):
                try:
                    if os.path.isfile(backup_path):
                        os.remove(backup_path)
                    elif os.path.isdir(backup_path):
                        shutil.rmtree(backup_path)

                    print(f"[CLEANUP] 删除旧备份: {backup_info['filename']}")
                    removed_count += 1
                except Exception as e:
                    print(f"[ERROR] 删除备份失败: {backup_info['filename']} - {e}")

        # 更新历史记录
        self.history = backups_to_keep
        self.save_history()

        return removed_count

    def calculate_project_hash(self) -> str:
        """计算项目哈希值"""
        hash_md5 = hashlib.md5()

        # 收集所有文件
        files = []
        for root, dirs, filenames in os.walk(self.project_path):
            for filename in filenames:
                file_path = os.path.join(root, filename)
                if not any(exclude in file_path for exclude in ['backups', '.git', '__pycache__', '.idea']):
                    files.append(file_path)

        # 计算哈希
        files.sort()  # 确保顺序一致
        for file_path in files:
            if os.path.isfile(file_path):
                with open(file_path, 'rb') as f:
                    for chunk in iter(lambda: f.read(4096), b''):
                        hash_md5.update(chunk)

        return hash_md5.hexdigest()

    def calculate_file_hash(self, file_path: str) -> str:
        """计算文件哈希值"""
        hash_md5 = hashlib.md5()
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b''):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()

    def format_size(self, size_bytes: int) -> str:
        """格式化文件大小"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} PB"

    def generate_backup_report(self) -> str:
        """生成备份报告"""
        backups = self.list_backups(limit=50)
        total_size = sum(b['size'] for b in backups)

        report = f"""
# 备份系统报告

## 项目信息
- **项目名称**: {self.project_name}
- **项目路径**: {self.project_path}
- **备份目录**: {self.backup_root}
- **报告生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## 备份配置
- **自动备份**: {'启用' if self.config['auto_backup_enabled'] else '禁用'}
- **备份间隔**: {self.config['backup_interval']} 秒
- **最大备份数**: {self.config['max_backups']}
- **压缩格式**: {self.config['compression'].upper()}

## 备份统计
- **总备份数**: {len(backups)}
- **总大小**: {self.format_size(total_size)}
- **最新备份**: {backups[0]['timestamp'] if backups else '无'}

## 备份列表
"""

        for i, backup in enumerate(backups, 1):
            status_icon = '✅' if backup.get('restored') else '📦'
            report += f"""
### {i}. {backup['filename']} {status_icon}
- **类型**: {backup['type']}
- **时间**: {backup['timestamp']}
- **大小**: {backup['size_human']}
- **文件数**: {backup['file_count']}
- **压缩**: {backup['compression']}
- **哈希**: {backup['backup_hash'][:8]}...
"""

            if backup.get('description'):
                report += f"- **描述**: {backup['description']}\n"

            if backup.get('restored'):
                report += f"- **已恢复**: 是 ({backup.get('restored_at', 'unknown')})\n"

        return report

    def save_backup_report(self, filepath: Optional[str] = None) -> str:
        """保存备份报告"""
        if filepath is None:
            filepath = os.path.join(self.backup_root, 'backup_report.md')

        report = self.generate_backup_report()

        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(report)

            print(f"[SAVE] 备份报告已保存: {filepath}")
            return filepath
        except Exception as e:
            print(f"[ERROR] 保存备份报告失败: {e}")
            return None

    def schedule_auto_backup(self, interval: Optional[int] = None) -> None:
        """
        设置定时备份

        Args:
            interval: 备份间隔（秒），None表示使用配置文件中的值
        """
        if interval is not None:
            self.config['backup_interval'] = interval
            self.config['auto_backup_enabled'] = True
            self.save_config()

        print(f"[SCHEDULE] 自动备份已设置:")
        print(f"  间隔: {self.config['backup_interval']} 秒 ({self.config['backup_interval']/60:.1f} 分钟)")
        print(f"  状态: {'启用' if self.config['auto_backup_enabled'] else '禁用'}")

    def enable_auto_backup(self) -> None:
        """启用自动备份"""
        self.config['auto_backup_enabled'] = True
        self.save_config()
        print("[AUTO-BACKUP] 自动备份已启用")

    def disable_auto_backup(self) -> None:
        """禁用自动备份"""
        self.config['auto_backup_enabled'] = False
        self.save_config()
        print("[AUTO-BACKUP] 自动备份已禁用")


def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="项目备份管理工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 创建手动备份
  python backup_manager.py --create --type manual --description "实验前备份"

  # 查看备份列表
  python backup_manager.py --list

  # 恢复备份
  python backup_manager.py --restore 20260521_120000

  # 生成备份报告
  python backup_manager.py --report

  # 清理旧备份
  python backup_manager.py --cleanup

  # 启用自动备份
  python backup_manager.py --enable-auto --interval 3600
        """
    )

    parser.add_argument("--project-path", type=str, default=".",
                       help="项目路径（默认为当前目录）")
    parser.add_argument("--backup-root", type=str,
                       help="备份根目录")
    parser.add_argument("--create", action="store_true",
                       help="创建备份")
    parser.add_argument("--type", type=str, default="manual",
                       choices=['manual', 'auto', 'pre_cleanup', 'pre_commit'],
                       help="备份类型")
    parser.add_argument("--description", type=str, default="",
                       help="备份描述")
    parser.add_argument("--no-compress", action="store_true",
                       help="不压缩备份")
    parser.add_argument("--list", action="store_true",
                       help="列出备份")
    parser.add_argument("--restore", type=str,
                       help="恢复备份（指定备份ID或文件名）")
    parser.add_argument("--restore-target", type=str,
                       help="恢复目标路径")
    parser.add_argument("--overwrite", action="store_true",
                       help="覆盖已存在的文件")
    parser.add_argument("--report", action="store_true",
                       help="生成备份报告")
    parser.add_argument("--cleanup", action="store_true",
                       help="清理旧备份")
    parser.add_argument("--enable-auto", action="store_true",
                       help="启用自动备份")
    parser.add_argument("--disable-auto", action="store_true",
                       help="禁用自动备份")
    parser.add_argument("--interval", type=int,
                       help="备份间隔（秒）")

    args = parser.parse_args()

    # 处理路径
    project_path = args.project_path
    if not os.path.isabs(project_path):
        project_path = os.path.abspath(project_path)

    # 检查项目路径
    if not os.path.exists(project_path):
        print(f"[ERROR] 项目路径不存在: {project_path}")
        exit(1)

    # 创建备份管理器
    manager = BackupManager(project_path, args.backup_root)

    # 执行相应操作
    if args.create:
        backup_path = manager.create_backup(
            backup_type=args.type,
            description=args.description,
            compress=not args.no_compress
        )
        if backup_path:
            print(f"\n[SUCCESS] 备份创建成功: {backup_path}")

    elif args.restore:
        success = manager.restore_backup(
            args.restore,
            restore_target=args.restore_target,
            overwrite=args.overwrite
        )
        if success:
            print("\n[SUCCESS] 备份恢复成功")
        else:
            print("\n[ERROR] 备份恢复失败")
            exit(1)

    elif args.list:
        backups = manager.list_backups()
        if not backups:
            print("[INFO] 没有找到备份")
        else:
            print(f"[INFO] 找到 {len(backups)} 个备份:\n")
            for i, backup in enumerate(backups, 1):
                status = '已恢复' if backup.get('restored') else '未恢复'
                print(f"{i}. {backup['filename']}")
                print(f"   类型: {backup['type']}, 时间: {backup['timestamp']}")
                print(f"   大小: {backup['size_human']}, 文件数: {backup['file_count']}")
                print(f"   状态: {status}\n")

    elif args.report:
        manager.save_backup_report()

    elif args.cleanup:
        removed_count = manager.cleanup_old_backups()
        print(f"\n[CLEANUP] 已删除 {removed_count} 个旧备份")

    elif args.enable_auto:
        manager.enable_auto_backup()
        if args.interval:
            manager.schedule_auto_backup(args.interval)

    elif args.disable_auto:
        manager.disable_auto_backup()

    else:
        # 默认：显示备份状态
        backups = manager.list_backups()
        print(f"[INFO] 备份状态:")
        print(f"  备份数量: {len(backups)}")
        print(f"  自动备份: {'启用' if manager.config['auto_backup_enabled'] else '禁用'}")
        print(f"  备份间隔: {manager.config['backup_interval']} 秒")
        print(f"  最大备份数: {manager.config['max_backups']}")
        print(f"  最新备份: {backups[0]['timestamp'] if backups else '无'}")

        if backups:
            print(f"\n[TIP] 使用 --list 查看详细备份列表")
        else:
            print(f"\n[TIP] 使用 --create 创建第一个备份")


if __name__ == "__main__":
    main()