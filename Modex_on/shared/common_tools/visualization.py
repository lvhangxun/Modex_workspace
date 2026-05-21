#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
可视化工具模块
提供各种数据可视化功能，支持高质量图表生成和保存
"""

import matplotlib.pyplot as plt
import matplotlib
import seaborn as sns
import pandas as pd
import numpy as np
from typing import Union, List, Tuple, Optional, Dict, Any
import os

# 设置中文字体支持
matplotlib.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans', 'Arial Unicode MS']
matplotlib.rcParams['axes.unicode_minus'] = False

# 设置图表样式
sns.set_style("whitegrid")
plt.rcParams['figure.dpi'] = 100
plt.rcParams['savefig.dpi'] = 300


class VisualizationTools:
    """可视化工具类"""

    def __init__(self, style: str = 'seaborn', figsize: Tuple[int, int] = (10, 6)):
        """
        初始化可视化工具

        Args:
            style: 图表样式
            figsize: 默认图表大小
        """
        self.style = style
        self.figsize = figsize
        self.figures = []  # 保存创建的图表

        # 设置样式
        if style == 'seaborn':
            sns.set_style("whitegrid")
        elif style == 'classic':
            plt.style.use('classic')
        elif style == 'ggplot':
            plt.style.use('ggplot')

    def plot_line_chart(self, x: Union[List, np.ndarray, pd.Series],
                       y: Union[List, np.ndarray, pd.Series],
                       title: str = "折线图",
                       xlabel: str = "X轴",
                       ylabel: str = "Y轴",
                       figsize: Optional[Tuple[int, int]] = None,
                       color: str = 'blue',
                       linewidth: float = 2.0,
                       marker: str = 'o',
                       grid: bool = True,
                       save_path: Optional[str] = None) -> plt.Figure:
        """
        绘制折线图

        Args:
            x: X轴数据
            y: Y轴数据
            title: 图表标题
            xlabel: X轴标签
            ylabel: Y轴标签
            figsize: 图表大小
            color: 线条颜色
            linewidth: 线条宽度
            marker: 数据点标记
            grid: 是否显示网格
            save_path: 保存路径（可选）

        Returns:
            matplotlib.figure.Figure: 图表对象
        """
        if figsize is None:
            figsize = self.figsize

        fig, ax = plt.subplots(figsize=figsize)

        ax.plot(x, y, color=color, linewidth=linewidth, marker=marker, label=ylabel)

        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)
        ax.legend(fontsize=10)
        ax.grid(grid, alpha=0.3)

        plt.tight_layout()

        if save_path:
            self.save_figure(fig, save_path)
        else:
            self.figures.append(fig)

        return fig

    def plot_scatter(self, x: Union[List, np.ndarray, pd.Series],
                    y: Union[List, np.ndarray, pd.Series],
                    title: str = "散点图",
                    xlabel: str = "X轴",
                    ylabel: str = "Y轴",
                    figsize: Optional[Tuple[int, int]] = None,
                    color: str = 'blue',
                    alpha: float = 0.6,
                    s: int = 50,
                    grid: bool = True,
                    trend_line: bool = False,
                    save_path: Optional[str] = None) -> plt.Figure:
        """
        绘制散点图

        Args:
            x: X轴数据
            y: Y轴数据
            title: 图表标题
            xlabel: X轴标签
            ylabel: Y轴标签
            figsize: 图表大小
            color: 点颜色
            alpha: 透明度
            s: 点大小
            grid: 是否显示网格
            trend_line: 是否添加趋势线
            save_path: 保存路径（可选）

        Returns:
            matplotlib.figure.Figure: 图表对象
        """
        if figsize is None:
            figsize = self.figsize

        fig, ax = plt.subplots(figsize=figsize)

        ax.scatter(x, y, color=color, alpha=alpha, s=s, label=ylabel)

        if trend_line:
            # 添加趋势线
            z = np.polyfit(x, y, 1)
            p = np.poly1d(z)
            ax.plot(x, p(x), "r--", alpha=0.8, linewidth=2, label='趋势线')

        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)
        ax.legend(fontsize=10)
        ax.grid(grid, alpha=0.3)

        plt.tight_layout()

        if save_path:
            self.save_figure(fig, save_path)
        else:
            self.figures.append(fig)

        return fig

    def plot_bar_chart(self, categories: Union[List, np.ndarray, pd.Series],
                      values: Union[List, np.ndarray, pd.Series],
                      title: str = "柱状图",
                      xlabel: str = "类别",
                      ylabel: str = "数值",
                      figsize: Optional[Tuple[int, int]] = None,
                      color: Union[str, List[str]] = 'steelblue',
                      horizontal: bool = False,
                      grid: bool = True,
                      save_path: Optional[str] = None) -> plt.Figure:
        """
        绘制柱状图

        Args:
            categories: 类别数据
            values: 数值数据
            title: 图表标题
            xlabel: X轴标签
            ylabel: Y轴标签
            figsize: 图表大小
            color: 柱子颜色
            horizontal: 是否水平柱状图
            grid: 是否显示网格
            save_path: 保存路径（可选）

        Returns:
            matplotlib.figure.Figure: 图表对象
        """
        if figsize is None:
            figsize = self.figsize

        fig, ax = plt.subplots(figsize=figsize)

        if horizontal:
            ax.barh(categories, values, color=color)
            ax.set_xlabel(ylabel, fontsize=12)
            ax.set_ylabel(xlabel, fontsize=12)
        else:
            ax.bar(categories, values, color=color)
            ax.set_xlabel(xlabel, fontsize=12)
            ax.set_ylabel(ylabel, fontsize=12)

        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.grid(grid, alpha=0.3, axis='y' if not horizontal else 'x')

        # 旋转x轴标签（如果类别过多）
        if len(categories) > 10 and not horizontal:
            plt.xticks(rotation=45, ha='right')

        plt.tight_layout()

        if save_path:
            self.save_figure(fig, save_path)
        else:
            self.figures.append(fig)

        return fig

    def plot_heatmap(self, data: Union[pd.DataFrame, np.ndarray],
                    title: str = "热力图",
                    xlabel: str = "X轴",
                    ylabel: str = "Y轴",
                    figsize: Optional[Tuple[int, int]] = None,
                    cmap: str = 'coolwarm',
                    annot: bool = True,
                    fmt: str = '.2f',
                    save_path: Optional[str] = None) -> plt.Figure:
        """
        绘制热力图

        Args:
            data: 数据（DataFrame或数组）
            title: 图表标题
            xlabel: X轴标签
            ylabel: Y轴标签
            figsize: 图表大小
            cmap: 颜色映射
            annot: 是否显示数值
            fmt: 数值格式
            save_path: 保存路径（可选）

        Returns:
            matplotlib.figure.Figure: 图表对象
        """
        if figsize is None:
            figsize = (10, 8)

        fig, ax = plt.subplots(figsize=figsize)

        # 转换为DataFrame（如果需要）
        if isinstance(data, np.ndarray):
            data = pd.DataFrame(data)

        sns.heatmap(data, annot=annot, fmt=fmt, cmap=cmap,
                   ax=ax, cbar_kws={'label': '数值'})

        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)

        plt.tight_layout()

        if save_path:
            self.save_figure(fig, save_path)
        else:
            self.figures.append(fig)

        return fig

    def plot_histogram(self, data: Union[List, np.ndarray, pd.Series],
                      title: str = "直方图",
                      xlabel: str = "数值",
                      ylabel: str = "频数",
                      bins: int = 30,
                      figsize: Optional[Tuple[int, int]] = None,
                      color: str = 'steelblue',
                      alpha: float = 0.7,
                      grid: bool = True,
                      save_path: Optional[str] = None) -> plt.Figure:
        """
        绘制直方图

        Args:
            data: 数据
            title: 图表标题
            xlabel: X轴标签
            ylabel: Y轴标签
            bins: 箱数
            figsize: 图表大小
            color: 柱子颜色
            alpha: 透明度
            grid: 是否显示网格
            save_path: 保存路径（可选）

        Returns:
            matplotlib.figure.Figure: 图表对象
        """
        if figsize is None:
            figsize = self.figsize

        fig, ax = plt.subplots(figsize=figsize)

        ax.hist(data, bins=bins, color=color, alpha=alpha, edgecolor='black')

        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)
        ax.grid(grid, alpha=0.3)

        plt.tight_layout()

        if save_path:
            self.save_figure(fig, save_path)
        else:
            self.figures.append(fig)

        return fig

    def plot_box_plot(self, data: Union[pd.DataFrame, Dict[str, List]],
                     title: str = "箱线图",
                     ylabel: str = "数值",
                     figsize: Optional[Tuple[int, int]] = None,
                     grid: bool = True,
                     save_path: Optional[str] = None) -> plt.Figure:
        """
        绘制箱线图

        Args:
            data: 数据（DataFrame或字典）
            title: 图表标题
            ylabel: Y轴标签
            figsize: 图表大小
            grid: 是否显示网格
            save_path: 保存路径（可选）

        Returns:
            matplotlib.figure.Figure: 图表对象
        """
        if figsize is None:
            figsize = (10, 6)

        fig, ax = plt.subplots(figsize=figsize)

        if isinstance(data, dict):
            data = pd.DataFrame(data)

        ax.boxplot(data.values, labels=data.columns)

        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_ylabel(ylabel, fontsize=12)
        ax.grid(grid, alpha=0.3)

        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()

        if save_path:
            self.save_figure(fig, save_path)
        else:
            self.figures.append(fig)

        return fig

    def plot_pie_chart(self, labels: List[str],
                      values: List[float],
                      title: str = "饼图",
                      figsize: Optional[Tuple[int, int]] = None,
                      colors: Optional[List[str]] = None,
                      autopct: str = '%1.1f%%',
                      explode: Optional[List[float]] = None,
                      save_path: Optional[str] = None) -> plt.Figure:
        """
        绘制饼图

        Args:
            labels: 标签列表
            values: 数值列表
            title: 图表标题
            figsize: 图表大小
            colors: 颜色列表
            autopct: 百分比格式
            explode: 突出显示的扇区
            save_path: 保存路径（可选）

        Returns:
            matplotlib.figure.Figure: 图表对象
        """
        if figsize is None:
            figsize = (8, 8)

        fig, ax = plt.subplots(figsize=figsize)

        ax.pie(values, labels=labels, colors=colors, autopct=autopct,
               explode=explode, startangle=90)

        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.axis('equal')  # 确保饼图是圆形

        plt.tight_layout()

        if save_path:
            self.save_figure(fig, save_path)
        else:
            self.figures.append(fig)

        return fig

    def plot_correlation_matrix(self, df: pd.DataFrame,
                               title: str = "相关性矩阵",
                               figsize: Optional[Tuple[int, int]] = None,
                               cmap: str = 'coolwarm',
                               annot: bool = True,
                               save_path: Optional[str] = None) -> plt.Figure:
        """
        绘制相关性矩阵

        Args:
            df: 数据框
            title: 图表标题
            figsize: 图表大小
            cmap: 颜色映射
            annot: 是否显示数值
            save_path: 保存路径（可选）

        Returns:
            matplotlib.figure.Figure: 图表对象
        """
        if figsize is None:
            figsize = (10, 8)

        # 计算相关性矩阵
        corr_matrix = df.corr()

        return self.plot_heatmap(corr_matrix, title=title, xlabel="变量", ylabel="变量",
                               figsize=figsize, cmap=cmap, annot=annot, save_path=save_path)

    def plot_time_series(self, dates: Union[List, pd.DatetimeIndex],
                       values: Union[List, np.ndarray, pd.Series],
                       title: str = "时间序列图",
                       ylabel: str = "数值",
                       figsize: Optional[Tuple[int, int]] = None,
                       color: str = 'blue',
                       linewidth: float = 2.0,
                       grid: bool = True,
                       save_path: Optional[str] = None) -> plt.Figure:
        """
        绘制时间序列图

        Args:
            dates: 日期数据
            values: 数值数据
            title: 图表标题
            ylabel: Y轴标签
            figsize: 图表大小
            color: 线条颜色
            linewidth: 线条宽度
            grid: 是否显示网格
            save_path: 保存路径（可选）

        Returns:
            matplotlib.figure.Figure: 图表对象
        """
        if figsize is None:
            figsize = (12, 6)

        fig, ax = plt.subplots(figsize=figsize)

        ax.plot(dates, values, color=color, linewidth=linewidth)

        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel("时间", fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)
        ax.grid(grid, alpha=0.3)

        # 格式化x轴日期显示
        import matplotlib.dates as mdates
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
        plt.xticks(rotation=45, ha='right')

        plt.tight_layout()

        if save_path:
            self.save_figure(fig, save_path)
        else:
            self.figures.append(fig)

        return fig

    def plot_subplots(self, plots_data: List[Dict[str, Any]],
                     title: str = "多子图",
                     figsize: Optional[Tuple[int, int]] = None,
                     rows: int = 2,
                     cols: int = 2,
                     save_path: Optional[str] = None) -> plt.Figure:
        """
        绘制多子图

        Args:
            plots_data: 子图数据列表，每个元素是一个字典，包含绘图参数
            title: 总标题
            figsize: 图表大小
            rows: 行数
            cols: 列数
            save_path: 保存路径（可选）

        Returns:
            matplotlib.figure.Figure: 图表对象
        """
        if figsize is None:
            figsize = (15, 10)

        fig, axes = plt.subplots(rows, cols, figsize=figsize)
        if rows * cols == 1:
            axes = np.array([axes])
        axes = axes.flatten()

        for i, plot_data in enumerate(plots_data):
            if i >= len(axes):
                break

            ax = axes[i]
            plot_type = plot_data.get('type', 'line')

            if plot_type == 'line':
                ax.plot(plot_data['x'], plot_data['y'], color=plot_data.get('color', 'blue'))
            elif plot_type == 'scatter':
                ax.scatter(plot_data['x'], plot_data['y'], color=plot_data.get('color', 'blue'))
            elif plot_type == 'bar':
                ax.bar(plot_data['x'], plot_data['y'], color=plot_data.get('color', 'steelblue'))
            elif plot_type == 'hist':
                ax.hist(plot_data['data'], bins=plot_data.get('bins', 30), color=plot_data.get('color', 'steelblue'))

            ax.set_title(plot_data.get('title', f'子图 {i+1}'), fontsize=10)
            ax.set_xlabel(plot_data.get('xlabel', 'X'), fontsize=8)
            ax.set_ylabel(plot_data.get('ylabel', 'Y'), fontsize=8)
            ax.grid(plot_data.get('grid', True), alpha=0.3)

        fig.suptitle(title, fontsize=16, fontweight='bold')
        plt.tight_layout()

        if save_path:
            self.save_figure(fig, save_path)
        else:
            self.figures.append(fig)

        return fig

    def save_figure(self, fig: plt.Figure, filename: str,
                   dpi: int = 300, format: str = 'png',
                   bbox_inches: str = 'tight') -> None:
        """
        保存图表

        Args:
            fig: 图表对象
            filename: 文件名
            dpi: 分辨率
            format: 文件格式
            bbox_inches: 边界框
        """
        # 确保目录存在
        os.makedirs(os.path.dirname(filename) if os.path.dirname(filename) else '.', exist_ok=True)

        # 保存图表
        fig.savefig(filename, dpi=dpi, format=format, bbox_inches=bbox_inches)
        print(f"[SAVE] 图表已保存: {filename}")

    def create_report_figures(self, data: pd.DataFrame,
                            output_dir: str = 'results/figures') -> List[str]:
        """
        创建报告所需的所有图表

        Args:
            data: 数据
            output_dir: 输出目录

        Returns:
            List[str]: 保存的文件路径列表
        """
        os.makedirs(output_dir, exist_ok=True)
        saved_files = []

        # 1. 数据分布直方图
        numeric_cols = data.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            fig = self.plot_histogram(data[col].dropna(),
                                     title=f'{col} 分布',
                                     xlabel=col,
                                     ylabel='频数')
            filepath = os.path.join(output_dir, f'hist_{col}.png')
            self.save_figure(fig, filepath)
            saved_files.append(filepath)
            plt.close(fig)

        # 2. 相关性矩阵
        if len(numeric_cols) > 1:
            fig = self.plot_correlation_matrix(data[numeric_cols],
                                             title='变量相关性矩阵')
            filepath = os.path.join(output_dir, 'correlation_matrix.png')
            self.save_figure(fig, filepath)
            saved_files.append(filepath)
            plt.close(fig)

        # 3. 箱线图
        if len(numeric_cols) > 0:
            fig = self.plot_box_plot(data[numeric_cols],
                                    title='数值变量箱线图')
            filepath = os.path.join(output_dir, 'boxplot.png')
            self.save_figure(fig, filepath)
            saved_files.append(filepath)
            plt.close(fig)

        print(f"[REPORT] 生成了 {len(saved_files)} 个图表文件")
        return saved_files

    def clear_figures(self) -> None:
        """清除所有保存的图表"""
        for fig in self.figures:
            plt.close(fig)
        self.figures.clear()
        print("[CLEAR] 已清除所有图表")


# 便捷函数
def save_figure(fig: plt.Figure, filename: str, dpi: int = 300) -> None:
    """便捷的图表保存函数"""
    viz = VisualizationTools()
    viz.save_figure(fig, filename, dpi=dpi)


def plot_results(x_data, y_data, title: str = "结果图表",
                save_path: Optional[str] = None) -> plt.Figure:
    """便捷的结果绘图函数"""
    viz = VisualizationTools()
    return viz.plot_line_chart(x_data, y_data, title=title, save_path=save_path)


if __name__ == "__main__":
    # 测试代码
    print("可视化工具模块测试")

    # 创建测试数据
    x = np.linspace(0, 10, 100)
    y = np.sin(x) + np.random.normal(0, 0.1, 100)

    categories = ['A', 'B', 'C', 'D', 'E']
    values = [23, 45, 56, 78, 32]

    # 创建可视化工具
    viz = VisualizationTools()

    # 测试折线图
    print("\n=== 测试折线图 ===")
    fig1 = viz.plot_line_chart(x, y, title="测试折线图", xlabel="X", ylabel="sin(X)")

    # 测试散点图
    print("\n=== 测试散点图 ===")
    fig2 = viz.plot_scatter(x[:50], y[:50], title="测试散点图", xlabel="X", ylabel="Y")

    # 测试柱状图
    print("\n=== 测试柱状图 ===")
    fig3 = viz.plot_bar_chart(categories, values, title="测试柱状图")

    # 测试热力图
    print("\n=== 测试热力图 ===")
    data_matrix = np.random.rand(5, 5)
    fig4 = viz.plot_heatmap(data_matrix, title="测试热力图")

    print("\n=== 所有测试完成 ===")