#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据处理工具模块
提供数据加载、清洗、转换、标准化等常用数据处理功能
"""

import pandas as pd
import numpy as np
from typing import Union, List, Dict, Any
import warnings


class DataProcessor:
    """数据处理工具类"""

    def __init__(self):
        self.data_history = []

    def load_data(self, file_path: str, sheet_name: Union[str, int, List[str], None] = None,
                  encoding: str = 'utf-8') -> pd.DataFrame:
        """
        加载数据文件，支持多种格式

        Args:
            file_path: 文件路径
            sheet_name: Excel表格名称（仅对Excel有效）
            encoding: 文件编码（仅对CSV有效）

        Returns:
            pandas.DataFrame: 加载的数据
        """
        try:
            file_extension = file_path.split('.')[-1].lower()

            if file_extension == 'csv':
                df = pd.read_csv(file_path, encoding=encoding)
            elif file_extension in ['xlsx', 'xls']:
                if sheet_name is not None:
                    df = pd.read_excel(file_path, sheet_name=sheet_name)
                else:
                    df = pd.read_excel(file_path)
            elif file_extension == 'json':
                df = pd.read_json(file_path, encoding=encoding)
            elif file_extension in ['txt', 'dat']:
                df = pd.read_csv(file_path, delimiter='\t', encoding=encoding)
            else:
                raise ValueError(f"不支持的文件格式: {file_extension}")

            # 保存加载历史
            self.data_history.append({
                'file_path': file_path,
                'shape': df.shape,
                'columns': list(df.columns),
                'timestamp': pd.Timestamp.now()
            })

            print(f"[OK] 数据加载成功: {file_path}")
            print(f"     数据形状: {df.shape}")
            print(f"     列名: {list(df.columns)}")

            return df

        except FileNotFoundError:
            print(f"[ERROR] 文件不存在: {file_path}")
            return None
        except Exception as e:
            print(f"[ERROR] 数据加载失败: {e}")
            return None

    def clean_data(self, df: pd.DataFrame,
                   drop_duplicates: bool = True,
                   handle_missing: str = 'auto',
                   remove_outliers: bool = False,
                   outlier_method: str = 'iqr') -> pd.DataFrame:
        """
        数据清洗

        Args:
            df: 原始数据
            drop_duplicates: 是否删除重复行
            handle_missing: 缺失值处理方式 ('auto', 'drop', 'fill', 'keep')
            remove_outliers: 是否删除异常值
            outlier_method: 异常值检测方法 ('iqr', 'zscore')

        Returns:
            pandas.DataFrame: 清洗后的数据
        """
        df_cleaned = df.copy()
        original_shape = df_cleaned.shape

        # 删除重复行
        if drop_duplicates:
            duplicates_count = df_cleaned.duplicated().sum()
            if duplicates_count > 0:
                df_cleaned = df_cleaned.drop_duplicates()
                print(f"[CLEAN] 删除重复行: {duplicates_count} 行")

        # 处理缺失值
        if handle_missing != 'keep':
            missing_before = df_cleaned.isnull().sum().sum()

            if handle_missing == 'drop':
                df_cleaned = df_cleaned.dropna()
                print(f"[CLEAN] 删除包含缺失值的行: {missing_before} 个缺失值")
            elif handle_missing == 'fill':
                # 数值列用均值填充，类别列用众数填充
                for col in df_cleaned.columns:
                    if df_cleaned[col].dtype in ['int64', 'float64']:
                        df_cleaned[col].fillna(df_cleaned[col].mean(), inplace=True)
                    else:
                        df_cleaned[col].fillna(df_cleaned[col].mode()[0], inplace=True)
                print(f"[CLEAN] 填充缺失值: {missing_before} 个")
            elif handle_missing == 'auto':
                # 自动选择：缺失值比例<5%删除，>30%放弃该列，否则填充
                for col in df_cleaned.columns:
                    missing_ratio = df_cleaned[col].isnull().sum() / len(df_cleaned)
                    if missing_ratio < 0.05:
                        df_cleaned = df_cleaned.dropna(subset=[col])
                    elif missing_ratio > 0.3:
                        print(f"[WARNING] 列 '{col}' 缺失值过多({missing_ratio:.1%})，建议删除")
                    else:
                        if df_cleaned[col].dtype in ['int64', 'float64']:
                            df_cleaned[col].fillna(df_cleaned[col].mean(), inplace=True)
                        else:
                            df_cleaned[col].fillna(df_cleaned[col].mode()[0], inplace=True)

        # 删除异常值
        if remove_outliers:
            if outlier_method == 'iqr':
                for col in df_cleaned.select_dtypes(include=[np.number]).columns:
                    Q1 = df_cleaned[col].quantile(0.25)
                    Q3 = df_cleaned[col].quantile(0.75)
                    IQR = Q3 - Q1
                    lower_bound = Q1 - 1.5 * IQR
                    upper_bound = Q3 + 1.5 * IQR
                    outliers = ((df_cleaned[col] < lower_bound) | (df_cleaned[col] > upper_bound)).sum()
                    if outliers > 0:
                        df_cleaned = df_cleaned[(df_cleaned[col] >= lower_bound) & (df_cleaned[col] <= upper_bound)]
                        print(f"[CLEAN] 列 '{col}' 删除异常值: {outliers} 个")

            elif outlier_method == 'zscore':
                for col in df_cleaned.select_dtypes(include=[np.number]).columns:
                    z_scores = np.abs((df_cleaned[col] - df_cleaned[col].mean()) / df_cleaned[col].std())
                    outliers = (z_scores > 3).sum()
                    if outliers > 0:
                        df_cleaned = df_cleaned[z_scores <= 3]
                        print(f"[CLEAN] 列 '{col}' 删除异常值: {outliers} 个")

        cleaned_shape = df_cleaned.shape
        print(f"[OK] 数据清洗完成: {original_shape} -> {cleaned_shape}")

        return df_cleaned

    def normalize_data(self, df: pd.DataFrame,
                      method: str = 'minmax',
                      columns: Union[List[str], None] = None) -> pd.DataFrame:
        """
        数据标准化

        Args:
            df: 原始数据
            method: 标准化方法 ('minmax', 'zscore', 'robust')
            columns: 需要标准化的列名，None表示所有数值列

        Returns:
            pandas.DataFrame: 标准化后的数据
        """
        df_normalized = df.copy()

        # 确定要标准化的列
        if columns is None:
            columns = df_normalized.select_dtypes(include=[np.number]).columns.tolist()
        else:
            columns = [col for col in columns if col in df_normalized.columns]

        if not columns:
            print("[WARNING] 没有找到需要标准化的数值列")
            return df_normalized

        # 执行标准化
        if method == 'minmax':
            for col in columns:
                min_val = df_normalized[col].min()
                max_val = df_normalized[col].max()
                if max_val != min_val:
                    df_normalized[col] = (df_normalized[col] - min_val) / (max_val - min_val)
                else:
                    df_normalized[col] = 0  # 避免除以零
            print(f"[NORMALIZE] Min-Max标准化完成: {len(columns)} 列")

        elif method == 'zscore':
            for col in columns:
                mean_val = df_normalized[col].mean()
                std_val = df_normalized[col].std()
                if std_val != 0:
                    df_normalized[col] = (df_normalized[col] - mean_val) / std_val
            print(f"[NORMALIZE] Z-Score标准化完成: {len(columns)} 列")

        elif method == 'robust':
            for col in columns:
                median_val = df_normalized[col].median()
                mad_val = np.median(np.abs(df_normalized[col] - median_val))
                if mad_val != 0:
                    df_normalized[col] = (df_normalized[col] - median_val) / mad_val
            print(f"[NORMALIZE] 鲁棒标准化完成: {len(columns)} 列")

        else:
            raise ValueError(f"不支持的标准化方法: {method}")

        return df_normalized

    def handle_missing_values(self, df: pd.DataFrame,
                             strategy: Union[str, Dict[str, str]] = 'mean') -> pd.DataFrame:
        """
        处理缺失值

        Args:
            df: 原始数据
            strategy: 处理策略，可以是字符串或字典
                     - 'mean': 均值填充
                     - 'median': 中位数填充
                     - 'mode': 众数填充
                     - 'forward': 前向填充
                     - 'backward': 后向填充
                     - dict: 为每列指定不同的策略

        Returns:
            pandas.DataFrame: 处理后的数据
        """
        df_handled = df.copy()

        if isinstance(strategy, str):
            strategy = {col: strategy for col in df_handled.columns}

        for col, strat in strategy.items():
            if col not in df_handled.columns:
                continue

            if df_handled[col].isnull().sum() == 0:
                continue

            missing_count = df_handled[col].isnull().sum()

            if strat == 'mean' and df_handled[col].dtype in ['int64', 'float64']:
                df_handled[col].fillna(df_handled[col].mean(), inplace=True)
                print(f"[MISSING] 列 '{col}' 用均值填充: {missing_count} 个")

            elif strat == 'median' and df_handled[col].dtype in ['int64', 'float64']:
                df_handled[col].fillna(df_handled[col].median(), inplace=True)
                print(f"[MISSING] 列 '{col}' 用中位数填充: {missing_count} 个")

            elif strat == 'mode':
                mode_val = df_handled[col].mode()
                if len(mode_val) > 0:
                    df_handled[col].fillna(mode_val[0], inplace=True)
                    print(f"[MISSING] 列 '{col}' 用众数填充: {missing_count} 个")

            elif strat == 'forward':
                df_handled[col].fillna(method='ffill', inplace=True)
                print(f"[MISSING] 列 '{col}' 用前向填充: {missing_count} 个")

            elif strat == 'backward':
                df_handled[col].fillna(method='bfill', inplace=True)
                print(f"[MISSING] 列 '{col}' 用后向填充: {missing_count} 个")

        return df_handled

    def convert_data_types(self, df: pd.DataFrame,
                          type_conversions: Dict[str, str]) -> pd.DataFrame:
        """
        数据类型转换

        Args:
            df: 原始数据
            type_conversions: 类型转换字典 {列名: 目标类型}
                            目标类型: 'int', 'float', 'str', 'datetime', 'category'

        Returns:
            pandas.DataFrame: 转换后的数据
        """
        df_converted = df.copy()

        for col, target_type in type_conversions.items():
            if col not in df_converted.columns:
                print(f"[WARNING] 列 '{col}' 不存在，跳过转换")
                continue

            try:
                original_type = df_converted[col].dtype

                if target_type == 'int':
                    df_converted[col] = pd.to_numeric(df_converted[col], errors='coerce').astype('Int64')
                elif target_type == 'float':
                    df_converted[col] = pd.to_numeric(df_converted[col], errors='coerce')
                elif target_type == 'str':
                    df_converted[col] = df_converted[col].astype(str)
                elif target_type == 'datetime':
                    df_converted[col] = pd.to_datetime(df_converted[col], errors='coerce')
                elif target_type == 'category':
                    df_converted[col] = df_converted[col].astype('category')
                else:
                    print(f"[WARNING] 不支持的目标类型: {target_type}")
                    continue

                new_type = df_converted[col].dtype
                print(f"[CONVERT] 列 '{col}': {original_type} -> {new_type}")

            except Exception as e:
                print(f"[ERROR] 列 '{col}' 转换失败: {e}")

        return df_converted

    def feature_engineering(self, df: pd.DataFrame,
                           operations: List[Dict[str, Any]]) -> pd.DataFrame:
        """
        特征工程

        Args:
            df: 原始数据
            operations: 操作列表，每个操作是一个字典
                      例如: [{'type': 'polynomial', 'columns': ['A', 'B'], 'degree': 2}]

        Returns:
            pandas.DataFrame: 特征工程后的数据
        """
        df_engineered = df.copy()

        for op in operations:
            op_type = op.get('type')

            if op_type == 'polynomial':
                # 多项式特征
                columns = op.get('columns', [])
                degree = op.get('degree', 2)

                for col in columns:
                    if col in df_engineered.columns:
                        for d in range(2, degree + 1):
                            new_col = f"{col}_poly_{d}"
                            df_engineered[new_col] = df_engineered[col] ** d
                            print(f"[FEATURE] 创建多项式特征: {new_col}")

            elif op_type == 'interaction':
                # 交互特征
                columns = op.get('columns', [])
                if len(columns) >= 2:
                    for i in range(len(columns)):
                        for j in range(i + 1, len(columns)):
                            col1, col2 = columns[i], columns[j]
                            if col1 in df_engineered.columns and col2 in df_engineered.columns:
                                new_col = f"{col1}_x_{col2}"
                                df_engineered[new_col] = df_engineered[col1] * df_engineered[col2]
                                print(f"[FEATURE] 创建交互特征: {new_col}")

            elif op_type == 'log':
                # 对数变换
                columns = op.get('columns', [])
                for col in columns:
                    if col in df_engineered.columns:
                        new_col = f"{col}_log"
                        # 避免log(0)或负数
                        df_engineered[new_col] = np.log1p(df_engineered[col].clip(lower=0))
                        print(f"[FEATURE] 创建对数特征: {new_col}")

            elif op_type == 'binning':
                # 分箱特征
                columns = op.get('columns', [])
                bins = op.get('bins', 5)
                labels = op.get('labels', None)

                for col in columns:
                    if col in df_engineered.columns:
                        new_col = f"{col}_binned"
                        df_engineered[new_col] = pd.cut(df_engineered[col], bins=bins, labels=labels)
                        print(f"[FEATURE] 创建分箱特征: {new_col}")

        return df_engineered

    def split_data(self, df: pd.DataFrame,
                   target_column: str,
                   test_size: float = 0.2,
                   random_state: int = 42) -> tuple:
        """
        数据分割

        Args:
            df: 数据
            target_column: 目标列名
            test_size: 测试集比例
            random_state: 随机种子

        Returns:
            tuple: (X_train, X_test, y_train, y_test)
        """
        from sklearn.model_selection import train_test_split

        if target_column not in df.columns:
            raise ValueError(f"目标列 '{target_column}' 不存在")

        X = df.drop(columns=[target_column])
        y = df[target_column]

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state
        )

        print(f"[SPLIT] 数据分割完成:")
        print(f"       训练集: {X_train.shape[0]} 样本")
        print(f"       测试集: {X_test.shape[0]} 样本")

        return X_train, X_test, y_train, y_test

    def get_data_info(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        获取数据信息

        Args:
            df: 数据

        Returns:
            dict: 数据信息字典
        """
        info = {
            'shape': df.shape,
            'columns': list(df.columns),
            'dtypes': df.dtypes.to_dict(),
            'missing_values': df.isnull().sum().to_dict(),
            'missing_percentage': (df.isnull().sum() / len(df) * 100).to_dict(),
            'memory_usage': df.memory_usage(deep=True).sum(),
            'numeric_columns': list(df.select_dtypes(include=[np.number]).columns),
            'categorical_columns': list(df.select_dtypes(include=['object', 'category']).columns),
            'datetime_columns': list(df.select_dtypes(include=['datetime64']).columns),
        }

        # 数值列统计
        numeric_df = df.select_dtypes(include=[np.number])
        if not numeric_df.empty:
            info['numeric_stats'] = numeric_df.describe().to_dict()

        return info


# 便捷函数
def load_data(file_path: str, **kwargs) -> pd.DataFrame:
    """便捷的数据加载函数"""
    processor = DataProcessor()
    return processor.load_data(file_path, **kwargs)


def clean_data(df: pd.DataFrame, **kwargs) -> pd.DataFrame:
    """便捷的数据清洗函数"""
    processor = DataProcessor()
    return processor.clean_data(df, **kwargs)


def normalize_data(df: pd.DataFrame, method: str = 'minmax', **kwargs) -> pd.DataFrame:
    """便捷的数据标准化函数"""
    processor = DataProcessor()
    return processor.normalize_data(df, method=method, **kwargs)


if __name__ == "__main__":
    # 测试代码
    print("数据处理工具模块测试")

    # 创建测试数据
    test_data = pd.DataFrame({
        'A': [1, 2, 3, 4, 5, np.nan, 7, 8, 9, 10],
        'B': [10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
        'C': ['a', 'b', 'a', 'c', 'b', 'a', 'c', 'b', 'a', 'c']
    })

    processor = DataProcessor()

    # 测试数据清洗
    print("\n=== 测试数据清洗 ===")
    cleaned_data = processor.clean_data(test_data, handle_missing='fill')

    # 测试数据标准化
    print("\n=== 测试数据标准化 ===")
    normalized_data = processor.normalize_data(cleaned_data, method='minmax')

    # 测试数据信息获取
    print("\n=== 测试数据信息获取 ===")
    info = processor.get_data_info(test_data)
    print(f"数据形状: {info['shape']}")
    print(f"缺失值: {info['missing_values']}")