# =============================================================================
# 工具函数
# =============================================================================
# 作者：用户名
# 日期：YYYY年
# 功能：通用工具函数
# =============================================================================
# AI辅助声明
# 使用AI工具辅助编程，工具信息如下：
# [1] Claude Code，Sonnet 4.6，Anthropic，YYYY年MM月DD日
# 主要贡献：工具函数设计、代码结构优化
# =============================================================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
import json
import warnings
from datetime import datetime
from scipy import optimize
from scipy.integrate import odeint
from scipy.signal import savgol_filter

# 导入配置
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import config

warnings.filterwarnings('ignore')

# =============================================================================
# 数据处理工具
# =============================================================================

def load_data(file_path, sheet_name=0, skiprows=0):
    """
    加载Excel数据文件

    Args:
        file_path: 文件路径
        sheet_name: 工作表名称或索引
        skiprows: 跳过的行数

    Returns:
        DataFrame或numpy数组
    """
    try:
        if file_path.endswith('.xlsx') or file_path.endswith('.xls'):
            df = pd.read_excel(file_path, sheet_name=sheet_name, skiprows=skiprows)
            return df
        elif file_path.endswith('.csv'):
            df = pd.read_csv(file_path, skiprows=skiprows)
            return df
        else:
            raise ValueError(f"不支持的文件格式: {file_path}")
    except Exception as e:
        print(f"加载数据失败: {e}")
        return None

def clean_data(df, dropna=True, fillna_method='ffill'):
    """
    数据清洗

    Args:
        df: 原始数据
        dropna: 是否删除缺失值
        fillna_method: 填充缺失值的方法

    Returns:
        清洗后的数据
    """
    df_clean = df.copy()

    if dropna:
        df_clean = df_clean.dropna()
    elif fillna_method:
        df_clean = df_clean.fillna(method=fillna_method)

    return df_clean

def normalize_data(df, method='minmax'):
    """
    数据标准化

    Args:
        df: 原始数据
        method: 标准化方法 ('minmax', 'zscore')

    Returns:
        标准化后的数据
    """
    df_normalized = df.copy()

    if method == 'minmax':
        # Min-Max标准化
        for column in df_normalized.select_dtypes(include=[np.number]).columns:
            min_val = df_normalized[column].min()
            max_val = df_normalized[column].max()
            df_normalized[column] = (df_normalized[column] - min_val) / (max_val - min_val)
    elif method == 'zscore':
        # Z-score标准化
        for column in df_normalized.select_dtypes(include=[np.number]).columns:
            mean_val = df_normalized[column].mean()
            std_val = df_normalized[column].std()
            df_normalized[column] = (df_normalized[column] - mean_val) / std_val

    return df_normalized

# =============================================================================
# 模型评估工具
# =============================================================================

def calculate_metrics(y_true, y_pred):
    """
    计算模型评估指标

    Args:
        y_true: 真实值
        y_pred: 预测值

    Returns:
        包含各项指标的字典
    """
    y_true = np.array(y_true)
    y_pred = np.array(y_pred)

    # R²
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    r2 = 1 - (ss_res / ss_tot) if ss_tot != 0 else 0

    # RMSE
    rmse = np.sqrt(np.mean((y_true - y_pred) ** 2))

    # MAE
    mae = np.mean(np.abs(y_true - y_pred))

    # MAPE
    mape = np.mean(np.abs((y_true - y_pred) / (y_true + 1e-10))) * 100

    # Max Error
    max_error = np.max(np.abs(y_true - y_pred))

    return {
        'R2': r2,
        'RMSE': rmse,
        'MAE': mae,
        'MAPE': mape,
        'Max_Error': max_error
    }

def print_metrics(metrics, title="模型评估指标"):
    """
    打印评估指标

    Args:
        metrics: 评估指标字典
        title: 标题
    """
    print(f"\n{title}")
    print("=" * 50)
    print(f"R²: {metrics['R2']:.4f}")
    print(f"RMSE: {metrics['RMSE']:.4f}")
    print(f"MAE: {metrics['MAE']:.4f}")
    print(f"MAPE: {metrics['MAPE']:.2f}%")
    print(f"Max Error: {metrics['Max_Error']:.4f}")
    print("=" * 50)

# =============================================================================
# 可视化工具
# =============================================================================

def setup_plot_style():
    """
    设置绘图风格
    """
    plt.rcParams.update(config.plt_style)
    plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
    plt.rcParams['axes.unicode_minus'] = False

def plot_line_chart(x, y, title, xlabel, ylabel, figsize=None, save_path=None):
    """
    绘制折线图

    Args:
        x: x轴数据
        y: y轴数据
        title: 图表标题
        xlabel: x轴标签
        ylabel: y轴标签
        figsize: 图表大小
        save_path: 保存路径

    Returns:
        matplotlib Figure对象
    """
    setup_plot_style()
    if figsize is None:
        figsize = config.plt_style['figure.figsize']

    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(x, y, linewidth=2)
    ax.set_title(title, fontsize=config.plt_style['axes.titlesize'])
    ax.set_xlabel(xlabel, fontsize=config.plt_style['axes.labelsize'])
    ax.set_ylabel(ylabel, fontsize=config.plt_style['axes.labelsize'])
    ax.grid(True, alpha=0.3)

    if save_path:
        save_figure(fig, save_path)

    return fig

def plot_scatter(x, y, title, xlabel, ylabel, figsize=None, save_path=None):
    """
    绘制散点图

    Args:
        x: x轴数据
        y: y轴数据
        title: 图表标题
        xlabel: x轴标签
        ylabel: y轴标签
        figsize: 图表大小
        save_path: 保存路径

    Returns:
        matplotlib Figure对象
    """
    setup_plot_style()
    if figsize is None:
        figsize = config.plt_style['figure.figsize']

    fig, ax = plt.subplots(figsize=figsize)
    ax.scatter(x, y, alpha=0.6, s=20)
    ax.set_title(title, fontsize=config.plt_style['axes.titlesize'])
    ax.set_xlabel(xlabel, fontsize=config.plt_style['axes.labelsize'])
    ax.set_ylabel(ylabel, fontsize=config.plt_style['axes.labelsize'])
    ax.grid(True, alpha=0.3)

    if save_path:
        save_figure(fig, save_path)

    return fig

def plot_bar_chart(categories, values, title, xlabel, ylabel, figsize=None, save_path=None):
    """
    绘制柱状图

    Args:
        categories: 类别标签
        values: 数值
        title: 图表标题
        xlabel: x轴标签
        ylabel: y轴标签
        figsize: 图表大小
        save_path: 保存路径

    Returns:
        matplotlib Figure对象
    """
    setup_plot_style()
    if figsize is None:
        figsize = config.plt_style['figure.figsize']

    fig, ax = plt.subplots(figsize=figsize)
    ax.bar(categories, values, alpha=0.8)
    ax.set_title(title, fontsize=config.plt_style['axes.titlesize'])
    ax.set_xlabel(xlabel, fontsize=config.plt_style['axes.labelsize'])
    ax.set_ylabel(ylabel, fontsize=config.plt_style['axes.labelsize'])
    ax.grid(True, alpha=0.3, axis='y')

    if save_path:
        save_figure(fig, save_path)

    return fig

def save_figure(fig, filename, dpi=None, format=None):
    """
    保存图表

    Args:
        fig: matplotlib Figure对象
        filename: 文件名
        dpi: 分辨率
        format: 文件格式
    """
    if dpi is None:
        dpi = config.FIGURE_DPI
    if format is None:
        format = config.FIGURE_FORMAT

    # 确保目录存在
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    fig.savefig(filename, dpi=dpi, format=format, bbox_inches='tight')
    plt.close(fig)

# =============================================================================
# 文件操作工具
# =============================================================================

def save_table(df, filename, format=None, encoding=None):
    """
    保存数据表

    Args:
        df: DataFrame
        filename: 文件名
        format: 文件格式
        encoding: 文件编码
    """
    if format is None:
        format = config.TABLE_FORMAT
    if encoding is None:
        encoding = config.OUTPUT_ENCODING

    # 确保目录存在
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    if format == 'csv':
        df.to_csv(filename, index=False, encoding=encoding)
    elif format == 'xlsx':
        df.to_excel(filename, index=False)
    else:
        raise ValueError(f"不支持的格式: {format}")

def save_results(data, filepath, format=None):
    """
    保存结果数据

    Args:
        data: 结果数据
        filepath: 文件路径
        format: 文件格式
    """
    if format is None:
        # 根据文件扩展名确定格式
        if filepath.endswith('.json'):
            format = 'json'
        elif filepath.endswith('.csv'):
            format = 'csv'
        elif filepath.endswith('.xlsx'):
            format = 'excel'
        else:
            format = 'json'

    # 确保目录存在
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    if format == 'json':
        with open(filepath, 'w', encoding=config.OUTPUT_ENCODING) as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    elif format == 'csv':
        if isinstance(data, dict):
            df = pd.DataFrame.from_dict(data)
        elif isinstance(data, list):
            df = pd.DataFrame(data)
        else:
            df = pd.DataFrame(data)
        df.to_csv(filepath, index=False, encoding=config.OUTPUT_ENCODING)
    elif format == 'excel':
        if isinstance(data, dict):
            df = pd.DataFrame.from_dict(data)
        elif isinstance(data, list):
            df = pd.DataFrame(data)
        else:
            df = pd.DataFrame(data)
        df.to_excel(filepath, index=False)

def load_results(filepath):
    """
    加载结果数据

    Args:
        filepath: 文件路径

    Returns:
        加载的数据
    """
    if filepath.endswith('.json'):
        with open(filepath, 'r', encoding=config.OUTPUT_ENCODING) as f:
            return json.load(f)
    elif filepath.endswith('.csv'):
        return pd.read_csv(filepath, encoding=config.OUTPUT_ENCODING)
    elif filepath.endswith('.xlsx'):
        return pd.read_excel(filepath)
    else:
        raise ValueError(f"不支持的文件格式: {filepath}")

# =============================================================================
# 数值计算工具
# =============================================================================

def rk4_step(func, y, t, h, *args):
    """
    四阶龙格-库塔法单步

    Args:
        func: 微分方程函数
        y: 当前状态
        t: 当前时间
        h: 步长
        *args: 其他参数

    Returns:
        下一步状态
    """
    k1 = func(y, t, *args)
    k2 = func(y + h * k1 / 2, t + h / 2, *args)
    k3 = func(y + h * k2 / 2, t + h / 2, *args)
    k4 = func(y + h * k3, t + h, *args)

    return y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6

def moving_average(data, window_size):
    """
    移动平均

    Args:
        data: 输入数据
        window_size: 窗口大小

    Returns:
        平滑后的数据
    """
    return np.convolve(data, np.ones(window_size) / window_size, mode='same')

def sg_filter(data, window_length=51, polyorder=3):
    """
    Savitzky-Golay滤波

    Args:
        data: 输入数据
        window_length: 窗口长度
        polyorder: 多项式阶数

    Returns:
        滤波后的数据
    """
    return savgol_filter(data, window_length, polyorder)

# =============================================================================
# 辅助工具
# =============================================================================

def print_separator(title=None, length=50):
    """
    打印分隔线

    Args:
        title: 标题
        length: 长度
    """
    if title:
        print(f"\n{title}")
        print("=" * length)
    else:
        print("=" * length)

def get_timestamp():
    """
    获取当前时间戳

    Returns:
        格式化的时间字符串
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def log_message(message, level="INFO"):
    """
    记录日志消息

    Args:
        message: 消息内容
        level: 日志级别
    """
    timestamp = get_timestamp()
    print(f"[{timestamp}] [{level}] {message}")

# =============================================================================
# 测试代码
# =============================================================================
if __name__ == "__main__":
    # 测试数据处理工具
    print("测试数据处理工具...")
    test_data = pd.DataFrame({
        'A': [1, 2, 3, 4, 5],
        'B': [10, 20, 30, 40, 50]
    })
    print("原始数据:")
    print(test_data)
    print("\n标准化数据:")
    print(normalize_data(test_data))

    # 测试模型评估工具
    print("\n测试模型评估工具...")
    y_true = np.array([1, 2, 3, 4, 5])
    y_pred = np.array([1.1, 2.1, 2.9, 4.1, 5.0])
    metrics = calculate_metrics(y_true, y_pred)
    print_metrics(metrics)

    print("\n所有工具函数测试完成!")