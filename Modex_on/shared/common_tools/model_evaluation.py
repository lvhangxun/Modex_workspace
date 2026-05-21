#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
模型评估工具模块
提供模型评估指标计算、交叉验证、特征重要性分析等功能
"""

import numpy as np
import pandas as pd
from typing import Union, List, Dict, Any, Tuple, Optional
from sklearn.model_selection import cross_val_score, KFold, StratifiedKFold
from sklearn.metrics import (
    mean_squared_error, mean_absolute_error, r2_score,
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report
)
import warnings


class ModelEvaluator:
    """模型评估工具类"""

    def __init__(self):
        self.evaluation_history = []
        self.best_models = {}

    def calculate_metrics(self, y_true: Union[np.ndarray, pd.Series],
                         y_pred: Union[np.ndarray, pd.Series],
                         task_type: str = 'regression') -> Dict[str, float]:
        """
        计算评估指标

        Args:
            y_true: 真实值
            y_pred: 预测值
            task_type: 任务类型 ('regression' 或 'classification')

        Returns:
            dict: 评估指标字典
        """
        y_true = np.array(y_true)
        y_pred = np.array(y_pred)

        metrics = {}

        if task_type == 'regression':
            metrics = {
                'mse': mean_squared_error(y_true, y_pred),
                'rmse': np.sqrt(mean_squared_error(y_true, y_pred)),
                'mae': mean_absolute_error(y_true, y_pred),
                'r2': r2_score(y_true, y_pred),
                'mape': self.calculate_mape(y_true, y_pred)
            }
        elif task_type == 'classification':
            metrics = {
                'accuracy': accuracy_score(y_true, y_pred),
                'precision': precision_score(y_true, y_pred, average='weighted'),
                'recall': recall_score(y_true, y_pred, average='weighted'),
                'f1': f1_score(y_true, y_pred, average='weighted')
            }
        else:
            raise ValueError(f"不支持的任务类型: {task_type}")

        # 保存评估历史
        self.evaluation_history.append({
            'task_type': task_type,
            'metrics': metrics,
            'sample_size': len(y_true)
        })

        return metrics

    def calculate_mape(self, y_true: Union[np.ndarray, pd.Series],
                      y_pred: Union[np.ndarray, pd.Series]) -> float:
        """
        计算平均绝对百分比误差 (MAPE)

        Args:
            y_true: 真实值
            y_pred: 预测值

        Returns:
            float: MAPE值
        """
        y_true = np.array(y_true)
        y_pred = np.array(y_pred)

        # 避免除以零
        mask = y_true != 0
        if not np.any(mask):
            return np.inf

        mape = np.mean(np.abs((y_true[mask] - y_pred[mask]) / y_true[mask])) * 100
        return mape

    def calculate_rmse(self, y_true: Union[np.ndarray, pd.Series],
                       y_pred: Union[np.ndarray, pd.Series]) -> float:
        """
        计算均方根误差 (RMSE)

        Args:
            y_true: 真实值
            y_pred: 预测值

        Returns:
            float: RMSE值
        """
        return np.sqrt(mean_squared_error(y_true, y_pred))

    def calculate_mae(self, y_true: Union[np.ndarray, pd.Series],
                      y_pred: Union[np.ndarray, pd.Series]) -> float:
        """
        计算平均绝对误差 (MAE)

        Args:
            y_true: 真实值
            y_pred: 预测值

        Returns:
            float: MAE值
        """
        return mean_absolute_error(y_true, y_pred)

    def calculate_r2(self, y_true: Union[np.ndarray, pd.Series],
                     y_pred: Union[np.ndarray, pd.Series]) -> float:
        """
        计算决定系数 (R²)

        Args:
            y_true: 真实值
            y_pred: 预测值

        Returns:
            float: R²值
        """
        return r2_score(y_true, y_pred)

    def cross_validation(self, model, X: Union[np.ndarray, pd.DataFrame],
                        y: Union[np.ndarray, pd.Series],
                        cv: int = 5,
                        scoring: str = 'neg_mean_squared_error',
                        task_type: str = 'regression') -> Dict[str, Any]:
        """
        交叉验证

        Args:
            model: 模型对象
            X: 特征数据
            y: 目标变量
            cv: 折数
            scoring: 评分标准
            task_type: 任务类型

        Returns:
            dict: 交叉验证结果
        """
        # 选择交叉验证策略
        if task_type == 'classification':
            kf = StratifiedKFold(n_splits=cv, shuffle=True, random_state=42)
        else:
            kf = KFold(n_splits=cv, shuffle=True, random_state=42)

        # 执行交叉验证
        cv_scores = cross_val_score(model, X, y, cv=kf, scoring=scoring)

        # 转换为正值（对于负的评分标准）
        if 'neg_' in scoring:
            cv_scores = -cv_scores

        results = {
            'cv_scores': cv_scores,
            'mean_score': np.mean(cv_scores),
            'std_score': np.std(cv_scores),
            'min_score': np.min(cv_scores),
            'max_score': np.max(cv_scores),
            'scoring': scoring
        }

        return results

    def feature_importance(self, model, feature_names: List[str],
                          top_n: Optional[int] = None) -> pd.DataFrame:
        """
        特征重要性分析

        Args:
            model: 训练好的模型
            feature_names: 特征名称列表
            top_n: 显示前N个重要特征

        Returns:
            pandas.DataFrame: 特征重要性数据框
        """
        # 尝试获取特征重要性
        if hasattr(model, 'feature_importances_'):
            importances = model.feature_importances_
        elif hasattr(model, 'coef_'):
            importances = np.abs(model.coef_).flatten()
        else:
            raise ValueError("模型不支持特征重要性分析")

        # 创建数据框
        importance_df = pd.DataFrame({
            'feature': feature_names,
            'importance': importances
        })

        # 按重要性排序
        importance_df = importance_df.sort_values('importance', ascending=False)

        # 选择前N个特征
        if top_n is not None and top_n < len(importance_df):
            importance_df = importance_df.head(top_n)

        # 归一化
        importance_df['normalized_importance'] = (
            importance_df['importance'] / importance_df['importance'].sum() * 100
        )

        return importance_df

    def residual_analysis(self, y_true: Union[np.ndarray, pd.Series],
                         y_pred: Union[np.ndarray, pd.Series]) -> Dict[str, Any]:
        """
        残差分析

        Args:
            y_true: 真实值
            y_pred: 预测值

        Returns:
            dict: 残差分析结果
        """
        y_true = np.array(y_true)
        y_pred = np.array(y_pred)

        residuals = y_true - y_pred

        analysis = {
            'residuals': residuals,
            'mean_residual': np.mean(residuals),
            'std_residual': np.std(residuals),
            'max_residual': np.max(residuals),
            'min_residual': np.min(residuals),
            'residual_skewness': self._calculate_skewness(residuals),
            'residual_kurtosis': self._calculate_kurtosis(residuals)
        }

        return analysis

    def _calculate_skewness(self, data: np.ndarray) -> float:
        """计算偏度"""
        from scipy.stats import skew
        return skew(data)

    def _calculate_kurtosis(self, data: np.ndarray) -> float:
        """计算峰度"""
        from scipy.stats import kurtosis
        return kurtosis(data)

    def model_comparison(self, models: Dict[str, Any],
                        X: Union[np.ndarray, pd.DataFrame],
                        y: Union[np.ndarray, pd.Series],
                        task_type: str = 'regression',
                        cv: int = 5) -> pd.DataFrame:
        """
        模型对比

        Args:
            models: 模型字典 {名称: 模型对象}
            X: 特征数据
            y: 目标变量
            task_type: 任务类型
            cv: 交叉验证折数

        Returns:
            pandas.DataFrame: 模型对比结果
        """
        comparison_results = []

        for model_name, model in models.items():
            try:
                # 交叉验证
                if task_type == 'regression':
                    scoring = 'neg_mean_squared_error'
                else:
                    scoring = 'accuracy'

                cv_result = self.cross_validation(model, X, y, cv=cv, scoring=scoring, task_type=task_type)

                comparison_results.append({
                    'model': model_name,
                    'mean_score': cv_result['mean_score'],
                    'std_score': cv_result['std_score'],
                    'min_score': cv_result['min_score'],
                    'max_score': cv_result['max_score']
                })

                print(f"[OK] 模型 {model_name} 评估完成")

            except Exception as e:
                print(f"[ERROR] 模型 {model_name} 评估失败: {e}")
                continue

        # 创建对比数据框
        comparison_df = pd.DataFrame(comparison_results)
        comparison_df = comparison_df.sort_values('mean_score', ascending=False)

        return comparison_df

    def classification_report_detailed(self, y_true: Union[np.ndarray, pd.Series],
                                       y_pred: Union[np.ndarray, pd.Series],
                                       class_names: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        详细的分类报告

        Args:
            y_true: 真实标签
            y_pred: 预测标签
            class_names: 类别名称

        Returns:
            dict: 详细分类报告
        """
        # 基本指标
        report = {
            'accuracy': accuracy_score(y_true, y_pred),
            'precision_macro': precision_score(y_true, y_pred, average='macro'),
            'recall_macro': recall_score(y_true, y_pred, average='macro'),
            'f1_macro': f1_score(y_true, y_pred, average='macro'),
            'precision_weighted': precision_score(y_true, y_pred, average='weighted'),
            'recall_weighted': recall_score(y_true, y_pred, average='weighted'),
            'f1_weighted': f1_score(y_true, y_pred, average='weighted')
        }

        # 混淆矩阵
        cm = confusion_matrix(y_true, y_pred)
        report['confusion_matrix'] = cm

        # 每个类别的详细指标
        if class_names is None:
            class_names = [f'Class_{i}' for i in range(len(cm))]

        class_report = classification_report(y_true, y_pred, target_names=class_names, output_dict=True)
        report['per_class_metrics'] = class_report

        return report

    def regression_report_detailed(self, y_true: Union[np.ndarray, pd.Series],
                                  y_pred: Union[np.ndarray, pd.Series]) -> Dict[str, Any]:
        """
        详细的回归报告

        Args:
            y_true: 真实值
            y_pred: 预测值

        Returns:
            dict: 详细回归报告
        """
        # 基本指标
        metrics = self.calculate_metrics(y_true, y_pred, task_type='regression')

        # 残差分析
        residual_analysis = self.residual_analysis(y_true, y_pred)

        # 预测误差分布
        errors = y_true - y_pred
        error_percentiles = {
            'p50': np.percentile(np.abs(errors), 50),
            'p75': np.percentile(np.abs(errors), 75),
            'p90': np.percentile(np.abs(errors), 90),
            'p95': np.percentile(np.abs(errors), 95),
            'p99': np.percentile(np.abs(errors), 99)
        }

        report = {
            'metrics': metrics,
            'residual_analysis': residual_analysis,
            'error_distribution': error_percentiles
        }

        return report

    def generate_evaluation_report(self, y_true: Union[np.ndarray, pd.Series],
                                   y_pred: Union[np.ndarray, pd.Series],
                                   task_type: str = 'regression',
                                   model_name: str = "Model") -> str:
        """
        生成评估报告

        Args:
            y_true: 真实值
            y_pred: 预测值
            task_type: 任务类型
            model_name: 模型名称

        Returns:
            str: 评估报告文本
        """
        if task_type == 'regression':
            report_data = self.regression_report_detailed(y_true, y_pred)

            report = f"""
# {model_name} - 回归模型评估报告

## 整体指标
- **R²**: {report_data['metrics']['r2']:.4f}
- **RMSE**: {report_data['metrics']['rmse']:.4f}
- **MAE**: {report_data['metrics']['mae']:.4f}
- **MAPE**: {report_data['metrics']['mape']:.2f}%

## 残差分析
- **平均残差**: {report_data['residual_analysis']['mean_residual']:.4f}
- **残差标准差**: {report_data['residual_analysis']['std_residual']:.4f}
- **残差偏度**: {report_data['residual_analysis']['residual_skewness']:.4f}
- **残差峰度**: {report_data['residual_analysis']['residual_kurtosis']:.4f}

## 误差分布
- **中位数误差**: {report_data['error_distribution']['p50']:.4f}
- **75分位误差**: {report_data['error_distribution']['p75']:.4f}
- **90分位误差**: {report_data['error_distribution']['p90']:.4f}
- **95分位误差**: {report_data['error_distribution']['p95']:.4f}
- **99分位误差**: {report_data['error_distribution']['p99']:.4f}
"""
        else:
            report_data = self.classification_report_detailed(y_true, y_pred)

            report = f"""
# {model_name} - 分类模型评估报告

## 整体指标
- **准确率**: {report_data['accuracy']:.4f}
- **精确率(宏平均)**: {report_data['precision_macro']:.4f}
- **召回率(宏平均)**: {report_data['recall_macro']:.4f}
- **F1分数(宏平均)**: {report_data['f1_macro']:.4f}

## 加权平均指标
- **精确率(加权)**: {report_data['precision_weighted']:.4f}
- **召回率(加权)**: {report_data['recall_weighted']:.4f}
- **F1分数(加权)**: {report_data['f1_weighted']:.4f}

## 混淆矩阵
```
{report_data['confusion_matrix']}
```

## 各类别详细指标
"""

            for class_name, metrics in report_data['per_class_metrics'].items():
                if class_name not in ['accuracy', 'macro avg', 'weighted avg']:
                    report += f"""
### {class_name}
- **精确率**: {metrics['precision']:.4f}
- **召回率**: {metrics['recall']:.4f}
- **F1分数**: {metrics['f1-score']:.4f}
- **支持数**: {metrics['support']}
"""

        return report

    def save_evaluation_report(self, report: str, filepath: str) -> None:
        """
        保存评估报告

        Args:
            report: 报告文本
            filepath: 保存路径
        """
        import os
        os.makedirs(os.path.dirname(filepath) if os.path.dirname(filepath) else '.', exist_ok=True)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(report)

        print(f"[SAVE] 评估报告已保存: {filepath}")


# 便捷函数
def calculate_metrics(y_true, y_pred, task_type: str = 'regression') -> Dict[str, float]:
    """便捷的指标计算函数"""
    evaluator = ModelEvaluator()
    return evaluator.calculate_metrics(y_true, y_pred, task_type)


def cross_validation(model, X, y, cv: int = 5) -> Dict[str, Any]:
    """便捷的交叉验证函数"""
    evaluator = ModelEvaluator()
    return evaluator.cross_validation(model, X, y, cv=cv)


if __name__ == "__main__":
    # 测试代码
    print("模型评估工具模块测试")

    # 创建测试数据
    np.random.seed(42)
    y_true = np.random.normal(100, 15, 100)
    y_pred = y_true + np.random.normal(0, 5, 100)

    # 创建评估器
    evaluator = ModelEvaluator()

    # 测试回归指标
    print("\n=== Test Regression Metrics ===")
    regression_metrics = evaluator.calculate_metrics(y_true, y_pred, task_type='regression')
    print(f"R2: {regression_metrics['r2']:.4f}")
    print(f"RMSE: {regression_metrics['rmse']:.4f}")
    print(f"MAE: {regression_metrics['mae']:.4f}")
    print(f"MAPE: {regression_metrics['mape']:.2f}%")

    # 测试分类指标
    print("\n=== Test Classification Metrics ===")
    y_true_clf = np.random.randint(0, 3, 100)
    y_pred_clf = np.random.randint(0, 3, 100)

    classification_metrics = evaluator.calculate_metrics(y_true_clf, y_pred_clf, task_type='classification')
    print(f"Accuracy: {classification_metrics['accuracy']:.4f}")
    print(f"Precision: {classification_metrics['precision']:.4f}")
    print(f"Recall: {classification_metrics['recall']:.4f}")
    print(f"F1 Score: {classification_metrics['f1']:.4f}")

    # 测试残差分析
    print("\n=== Test Residual Analysis ===")
    residual_analysis = evaluator.residual_analysis(y_true, y_pred)
    print(f"Mean Residual: {residual_analysis['mean_residual']:.4f}")
    print(f"Std Residual: {residual_analysis['std_residual']:.4f}")

    # 测试报告生成
    print("\n=== Test Report Generation ===")
    report = evaluator.generate_evaluation_report(y_true, y_pred, task_type='regression', model_name="Test Model")
    print(f"Report generated successfully, length: {len(report)} characters")

    print("\n=== All Tests Completed ===")