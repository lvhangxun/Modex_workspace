#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文件操作工具模块
提供文件读写、目录管理、备份等常用文件操作功能
"""

import os
import shutil
import json
import pickle
import pandas as pd
import numpy as np
from typing import Union, Any, Dict, List
from datetime import datetime
import hashlib


class FileOperations:
    """文件操作工具类"""

    def __init__(self, base_path: str = '.'):
        """
        初始化文件操作工具

        Args:
            base_path: 基础路径
        """
        self.base_path = base_path
        self.operation_log = []

    def save_results(self, data: Any,
                    filepath: str,
                    format: str = 'auto',
                    **kwargs) -> bool:
        """
        保存结果到文件

        Args:
            data: 要保存的数据
            filepath: 文件路径
            format: 文件格式 ('auto', 'csv', 'excel', 'json', 'pickle', 'txt')
            **kwargs: 其他参数（如Excel的sheet_name等）

        Returns:
            bool: 是否保存成功
        """
        try:
            # 确保目录存在
            os.makedirs(os.path.dirname(filepath) if os.path.dirname(filepath) else '.', exist_ok=True)

            # 自动检测格式
            if format == 'auto':
                ext = os.path.splitext(filepath)[1].lower()
                if ext == '.csv':
                    format = 'csv'
                elif ext in ['.xlsx', '.xls']:
                    format = 'excel'
                elif ext == '.json':
                    format = 'json'
                elif ext == '.pkl':
                    format = 'pickle'
                elif ext in ['.txt', '.md']:
                    format = 'txt'
                else:
                    format = 'txt'

            # 根据格式保存
            if format == 'csv':
                if isinstance(data, pd.DataFrame):
                    data.to_csv(filepath, index=False, encoding='utf-8', **kwargs)
                else:
                    pd.DataFrame(data).to_csv(filepath, index=False, encoding='utf-8')

            elif format == 'excel':
                if isinstance(data, pd.DataFrame):
                    data.to_excel(filepath, index=False, **kwargs)
                else:
                    pd.DataFrame(data).to_excel(filepath, index=False, **kwargs)

            elif format == 'json':
                with open(filepath, 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=2, **kwargs)

            elif format == 'pickle':
                with open(filepath, 'wb') as f:
                    pickle.dump(data, f, **kwargs)

            elif format == 'txt':
                if isinstance(data, str):
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(data)
                else:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(str(data))

            else:
                raise ValueError(f"不支持的文件格式: {format}")

            # 记录操作
            self.operation_log.append({
                'operation': 'save',
                'filepath': filepath,
                'format': format,
                'timestamp': datetime.now(),
                'success': True
            })

            print(f"[SAVE] 文件保存成功: {filepath}")
            return True

        except Exception as e:
            print(f"[ERROR] 文件保存失败: {e}")
            self.operation_log.append({
                'operation': 'save',
                'filepath': filepath,
                'format': format,
                'timestamp': datetime.now(),
                'success': False,
                'error': str(e)
            })
            return False

    def load_results(self, filepath: str,
                    format: str = 'auto',
                    **kwargs) -> Any:
        """
        从文件加载数据

        Args:
            filepath: 文件路径
            format: 文件格式 ('auto', 'csv', 'excel', 'json', 'pickle', 'txt')
            **kwargs: 其他参数

        Returns:
            Any: 加载的数据
        """
        try:
            if not os.path.exists(filepath):
                print(f"[ERROR] 文件不存在: {filepath}")
                return None

            # 自动检测格式
            if format == 'auto':
                ext = os.path.splitext(filepath)[1].lower()
                if ext == '.csv':
                    format = 'csv'
                elif ext in ['.xlsx', '.xls']:
                    format = 'excel'
                elif ext == '.json':
                    format = 'json'
                elif ext == '.pkl':
                    format = 'pickle'
                elif ext in ['.txt', '.md']:
                    format = 'txt'
                else:
                    format = 'txt'

            # 根据格式加载
            if format == 'csv':
                data = pd.read_csv(filepath, encoding='utf-8', **kwargs)

            elif format == 'excel':
                data = pd.read_excel(filepath, **kwargs)

            elif format == 'json':
                with open(filepath, 'r', encoding='utf-8') as f:
                    data = json.load(f, **kwargs)

            elif format == 'pickle':
                with open(filepath, 'rb') as f:
                    data = pickle.load(f, **kwargs)

            elif format == 'txt':
                with open(filepath, 'r', encoding='utf-8') as f:
                    data = f.read(**kwargs)

            else:
                raise ValueError(f"不支持的文件格式: {format}")

            # 记录操作
            self.operation_log.append({
                'operation': 'load',
                'filepath': filepath,
                'format': format,
                'timestamp': datetime.now(),
                'success': True
            })

            print(f"[LOAD] 文件加载成功: {filepath}")
            return data

        except Exception as e:
            print(f"[ERROR] 文件加载失败: {e}")
            self.operation_log.append({
                'operation': 'load',
                'filepath': filepath,
                'format': format,
                'timestamp': datetime.now(),
                'success': False,
                'error': str(e)
            })
            return None

    def create_directory(self, dirpath: str,
                       exist_ok: bool = True) -> bool:
        """
        创建目录

        Args:
            dirpath: 目录路径
            exist_ok: 如果目录存在是否报错

        Returns:
            bool: 是否创建成功
        """
        try:
            os.makedirs(dirpath, exist_ok=exist_ok)
            print(f"[DIR] 目录创建成功: {dirpath}")
            return True
        except Exception as e:
            print(f"[ERROR] 目录创建失败: {e}")
            return False

    def backup_file(self, filepath: str,
                   backup_dir: str = './backups',
                   prefix: str = 'backup_') -> str:
        """
        备份文件

        Args:
            filepath: 原文件路径
            backup_dir: 备份目录
            prefix: 备份文件前缀

        Returns:
            str: 备份文件路径
        """
        try:
            if not os.path.exists(filepath):
                print(f"[ERROR] 原文件不存在: {filepath}")
                return None

            # 创建备份目录
            os.makedirs(backup_dir, exist_ok=True)

            # 生成备份文件名
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = os.path.basename(filepath)
            backup_filename = f"{prefix}{timestamp}_{filename}"
            backup_filepath = os.path.join(backup_dir, backup_filename)

            # 复制文件
            shutil.copy2(filepath, backup_filepath)

            print(f"[BACKUP] 文件备份成功: {backup_filepath}")
            return backup_filepath

        except Exception as e:
            print(f"[ERROR] 文件备份失败: {e}")
            return None

    def get_file_info(self, filepath: str) -> Dict[str, Any]:
        """
        获取文件信息

        Args:
            filepath: 文件路径

        Returns:
            dict: 文件信息字典
        """
        try:
            if not os.path.exists(filepath):
                return {'error': '文件不存在'}

            stat_info = os.stat(filepath)
            file_hash = self._calculate_file_hash(filepath)

            info = {
                'filepath': filepath,
                'filename': os.path.basename(filepath),
                'extension': os.path.splitext(filepath)[1],
                'size': stat_info.st_size,
                'size_human': self._format_size(stat_info.st_size),
                'created_time': datetime.fromtimestamp(stat_info.st_ctime),
                'modified_time': datetime.fromtimestamp(stat_info.st_mtime),
                'accessed_time': datetime.fromtimestamp(stat_info.st_atime),
                'md5_hash': file_hash,
                'is_file': os.path.isfile(filepath),
                'is_directory': os.path.isdir(filepath)
            }

            return info

        except Exception as e:
            return {'error': str(e)}

    def _calculate_file_hash(self, filepath: str,
                            algorithm: str = 'md5') -> str:
        """计算文件哈希值"""
        hash_func = hashlib.new(algorithm)

        with open(filepath, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b''):
                hash_func.update(chunk)

        return hash_func.hexdigest()

    def _format_size(self, size_bytes: int) -> str:
        """格式化文件大小"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} PB"

    def list_files(self, directory: str,
                   pattern: str = '*',
                   recursive: bool = False) -> List[str]:
        """
        列出目录中的文件

        Args:
            directory: 目录路径
            pattern: 文件匹配模式
            recursive: 是否递归搜索

        Returns:
            List[str]: 文件路径列表
        """
        import glob

        if recursive:
            search_pattern = os.path.join(directory, '**', pattern)
            files = glob.glob(search_pattern, recursive=True)
        else:
            search_pattern = os.path.join(directory, pattern)
            files = glob.glob(search_pattern)

        # 过滤出文件（不包括目录）
        files = [f for f in files if os.path.isfile(f)]

        return sorted(files)

    def delete_files(self, filepaths: Union[str, List[str]],
                    confirm: bool = True) -> bool:
        """
        删除文件

        Args:
            filepaths: 文件路径或路径列表
            confirm: 是否确认删除

        Returns:
            bool: 是否删除成功
        """
        if isinstance(filepaths, str):
            filepaths = [filepaths]

        if confirm:
            print(f"[WARNING] 即将删除 {len(filepaths)} 个文件:")
            for filepath in filepaths:
                print(f"  - {filepath}")

            response = input("确认删除? (yes/no): ")
            if response.lower() != 'yes':
                print("[CANCEL] 删除操作已取消")
                return False

        success_count = 0
        for filepath in filepaths:
            try:
                if os.path.exists(filepath):
                    os.remove(filepath)
                    print(f"[DELETE] 文件删除成功: {filepath}")
                    success_count += 1
                else:
                    print(f"[WARNING] 文件不存在: {filepath}")
            except Exception as e:
                print(f"[ERROR] 文件删除失败: {filepath} - {e}")

        print(f"[SUMMARY] 成功删除 {success_count}/{len(filepaths)} 个文件")
        return success_count == len(filepaths)

    def copy_files(self, src_files: Union[str, List[str]],
                  dst_dir: str,
                  overwrite: bool = False) -> bool:
        """
        复制文件到目标目录

        Args:
            src_files: 源文件路径或路径列表
            dst_dir: 目标目录
            overwrite: 是否覆盖已存在的文件

        Returns:
            bool: 是否复制成功
        """
        if isinstance(src_files, str):
            src_files = [src_files]

        # 创建目标目录
        os.makedirs(dst_dir, exist_ok=True)

        success_count = 0
        for src_file in src_files:
            try:
                if not os.path.exists(src_file):
                    print(f"[WARNING] 源文件不存在: {src_file}")
                    continue

                dst_file = os.path.join(dst_dir, os.path.basename(src_file))

                # 检查是否覆盖
                if os.path.exists(dst_file) and not overwrite:
                    print(f"[SKIP] 文件已存在: {dst_file}")
                    continue

                shutil.copy2(src_file, dst_file)
                print(f"[COPY] 文件复制成功: {src_file} -> {dst_file}")
                success_count += 1

            except Exception as e:
                print(f"[ERROR] 文件复制失败: {src_file} - {e}")

        print(f"[SUMMARY] 成功复制 {success_count}/{len(src_files)} 个文件")
        return success_count == len(src_files)

    def move_files(self, src_files: Union[str, List[str]],
                  dst_dir: str,
                  overwrite: bool = False) -> bool:
        """
        移动文件到目标目录

        Args:
            src_files: 源文件路径或路径列表
            dst_dir: 目标目录
            overwrite: 是否覆盖已存在的文件

        Returns:
            bool: 是否移动成功
        """
        if isinstance(src_files, str):
            src_files = [src_files]

        # 创建目标目录
        os.makedirs(dst_dir, exist_ok=True)

        success_count = 0
        for src_file in src_files:
            try:
                if not os.path.exists(src_file):
                    print(f"[WARNING] 源文件不存在: {src_file}")
                    continue

                dst_file = os.path.join(dst_dir, os.path.basename(src_file))

                # 检查是否覆盖
                if os.path.exists(dst_file) and not overwrite:
                    print(f"[SKIP] 文件已存在: {dst_file}")
                    continue

                shutil.move(src_file, dst_file)
                print(f"[MOVE] 文件移动成功: {src_file} -> {dst_file}")
                success_count += 1

            except Exception as e:
                print(f"[ERROR] 文件移动失败: {src_file} - {e}")

        print(f"[SUMMARY] 成功移动 {success_count}/{len(src_files)} 个文件")
        return success_count == len(src_files)

    def clean_directory(self, directory: str,
                       pattern: str = '*',
                       dry_run: bool = True) -> List[str]:
        """
        清理目录中的文件

        Args:
            directory: 目录路径
            pattern: 文件匹配模式
            dry_run: 是否只是演练（不实际删除）

        Returns:
            List[str]: 将被删除的文件列表
        """
        files_to_delete = self.list_files(directory, pattern=pattern)

        if dry_run:
            print(f"[DRY RUN] 将删除 {len(files_to_delete)} 个文件:")
            for filepath in files_to_delete:
                info = self.get_file_info(filepath)
                print(f"  - {info['filename']} ({info['size_human']}, {info['modified_time']})")
            return files_to_delete
        else:
            return self.delete_files(files_to_delete, confirm=False)

    def get_operation_log(self) -> List[Dict[str, Any]]:
        """获取操作日志"""
        return self.operation_log

    def clear_operation_log(self) -> None:
        """清空操作日志"""
        self.operation_log.clear()
        print("[LOG] 操作日志已清空")

    def save_operation_log(self, filepath: str) -> bool:
        """保存操作日志到文件"""
        return self.save_results(self.operation_log, filepath, format='json')


# 便捷函数
def save_results(data: Any, filepath: str, **kwargs) -> bool:
    """便捷的结果保存函数"""
    file_ops = FileOperations()
    return file_ops.save_results(data, filepath, **kwargs)


def load_results(filepath: str, **kwargs) -> Any:
    """便捷的结果加载函数"""
    file_ops = FileOperations()
    return file_ops.load_results(filepath, **kwargs)


def create_directory(dirpath: str) -> bool:
    """便捷的目录创建函数"""
    file_ops = FileOperations()
    return file_ops.create_directory(dirpath)


def backup_file(filepath: str, **kwargs) -> str:
    """便捷的文件备份函数"""
    file_ops = FileOperations()
    return file_ops.backup_file(filepath, **kwargs)


if __name__ == "__main__":
    # 测试代码
    print("文件操作工具模块测试")

    # 创建文件操作工具
    file_ops = FileOperations()

    # 测试目录创建
    print("\n=== 测试目录创建 ===")
    test_dir = './test_directory'
    file_ops.create_directory(test_dir)

    # 测试文件保存
    print("\n=== 测试文件保存 ===")
    test_data = pd.DataFrame({
        'A': [1, 2, 3, 4, 5],
        'B': [10, 20, 30, 40, 50],
        'C': ['a', 'b', 'c', 'd', 'e']
    })

    csv_file = os.path.join(test_dir, 'test_data.csv')
    file_ops.save_results(test_data, csv_file, format='csv')

    json_file = os.path.join(test_dir, 'test_config.json')
    config_data = {'param1': 100, 'param2': 'test', 'param3': [1, 2, 3]}
    file_ops.save_results(config_data, json_file, format='json')

    # 测试文件加载
    print("\n=== 测试文件加载 ===")
    loaded_data = file_ops.load_results(csv_file)
    print(f"加载数据形状: {loaded_data.shape}")

    loaded_config = file_ops.load_results(json_file)
    print(f"加载配置: {loaded_config}")

    # 测试文件信息获取
    print("\n=== 测试文件信息获取 ===")
    file_info = file_ops.get_file_info(csv_file)
    print(f"文件信息: {file_info['filename']}, 大小: {file_info['size_human']}")

    # 测试文件备份
    print("\n=== 测试文件备份 ===")
    backup_file = file_ops.backup_file(csv_file)
    print(f"备份文件: {backup_file}")

    # 测试文件列表
    print("\n=== 测试文件列表 ===")
    files = file_ops.list_files(test_dir)
    print(f"目录中的文件: {files}")

    # 清理测试文件
    print("\n=== 清理测试文件 ===")
    import shutil
    if os.path.exists(test_dir):
        shutil.rmtree(test_dir)
        print(f"[CLEAN] 测试目录已删除: {test_dir}")

    if os.path.exists('./backups'):
        shutil.rmtree('./backups')
        print(f"[CLEAN] 备份目录已删除: ./backups")

    print("\n=== 所有测试完成 ===")