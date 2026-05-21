# =============================================================================
# 配置参数
# =============================================================================
# 作者：用户名
# 日期：YYYY年
# 功能：全局配置参数
# =============================================================================
# AI辅助声明
# 使用AI工具辅助编程，工具信息如下：
# [1] Claude Code，Sonnet 4.6，Anthropic，YYYY年MM月DD日
# 主要贡献：代码结构设计、参数配置规范化
# =============================================================================

import os

# =============================================================================
# 项目路径配置
# =============================================================================
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(PROJECT_ROOT, 'data')
DOCS_DIR = os.path.join(PROJECT_ROOT, 'docs')
RESULTS_DIR = os.path.join(PROJECT_ROOT, 'results')
WORKSPACES_DIR = os.path.join(PROJECT_ROOT, 'workspaces')
FIGURES_DIR = os.path.join(PROJECT_ROOT, 'figures')
PAPERS_DIR = os.path.join(PROJECT_ROOT, 'papers')

# 共享资源路径
SHARED_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(PROJECT_ROOT)))
SHARED_TOOLS_DIR = os.path.join(SHARED_ROOT, 'shared', 'common_tools')

# =============================================================================
# 物理参数配置（根据具体题目修改）
# =============================================================================
G = 9.8                    # 重力加速度 (m/s²)
# 在这里添加题目特定的物理参数
# 示例：
# M_CAR = 33000            # 车体质量 (kg)
# M_FRAME = 3000           # 悬浮架质量 (kg)
# K_SPRING = 2e7           # 弹簧刚度 (N/m)

# =============================================================================
# 计算参数配置
# =============================================================================
DT = 0.001                 # 时间步长 (s)
T_MAX = 10.0               # 最大时间 (s)
MAX_ITERATIONS = 10000     # 最大迭代次数
TOLERANCE = 1e-6           # 收敛容差

# =============================================================================
# 可视化配置
# =============================================================================
plt_style = {
    'figure.figsize': (10, 6),
    'font.size': 10,
    'axes.labelsize': 12,
    'axes.titlesize': 14,
    'legend.fontsize': 10,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
}

FIGURE_DPI = 300           # 图片分辨率
FIGURE_FORMAT = 'png'      # 图片格式

# =============================================================================
# 数据文件配置
# =============================================================================
DATA_FILES = {
    'problem1': os.path.join(DATA_DIR, '附件1.xlsx'),
    'problem2': os.path.join(DATA_DIR, '附件2.xlsx'),
    'problem3': os.path.join(DATA_DIR, '附件3.xlsx'),
    'problem4': os.path.join(DATA_DIR, '附件4.xlsx'),
}

# =============================================================================
# 输出配置
# =============================================================================
OUTPUT_ENCODING = 'utf-8'  # 文件编码
TABLE_FORMAT = 'csv'       # 表格格式
REPORT_FORMAT = 'markdown' # 报告格式

# =============================================================================
# 故障检测阈值（根据具体题目修改）
# =============================================================================
# 示例：
# ETA_MIN = 0.8            # η正常下限
# ETA_MAX = 1.2            # η正常上限
# ETA_THRESHOLD = 0.2      # |η-1| 的阈值

# =============================================================================
# 调试配置
# =============================================================================
DEBUG = False             # 调试模式
VERBOSE = True            # 详细输出
LOG_LEVEL = 'INFO'        # 日志级别

# =============================================================================
# 性能配置
# =============================================================================
USE_MULTIPROCESSING = False  # 是否使用多进程
NUM_PROCESSES = 4           # 进程数
CHUNK_SIZE = 1000           # 数据块大小

# =============================================================================
# 辅助函数
# =============================================================================
def get_shared_tool_path(tool_name):
    """
    获取共享工具的路径

    Args:
        tool_name: 工具文件名（如 'data_processing.py'）

    Returns:
        工具文件的完整路径
    """
    return os.path.join(SHARED_TOOLS_DIR, tool_name)

def get_problem_data_path(problem_num):
    """
    获取问题数据文件的路径

    Args:
        problem_num: 问题编号（1, 2, 3, 4）

    Returns:
        数据文件的完整路径
    """
    key = f'problem{problem_num}'
    return DATA_FILES.get(key, None)

def get_problem_result_path(problem_num):
    """
    获取问题结果目录的路径

    Args:
        problem_num: 问题编号（1, 2, 3, 4）

    Returns:
        结果目录的完整路径
    """
    problem_dir = f'problem_{problem_num:02d}'
    return os.path.join(RESULTS_DIR, problem_dir)

def ensure_directories():
    """
    确保所有必要的目录存在
    """
    directories = [
        DATA_DIR,
        DOCS_DIR,
        RESULTS_DIR,
        WORKSPACES_DIR,
        FIGURES_DIR,
        PAPERS_DIR,
    ]

    for directory in directories:
        os.makedirs(directory, exist_ok=True)

    # 确保各问题结果目录存在
    for i in range(1, 5):
        problem_result_dir = get_problem_result_path(i)
        os.makedirs(os.path.join(problem_result_dir, 'figures'), exist_ok=True)
        os.makedirs(os.path.join(problem_result_dir, 'tables'), exist_ok=True)

if __name__ == "__main__":
    # 测试配置
    print("项目根目录:", PROJECT_ROOT)
    print("数据目录:", DATA_DIR)
    print("结果目录:", RESULTS_DIR)
    print("共享工具目录:", SHARED_TOOLS_DIR)

    # 确保目录存在
    ensure_directories()
    print("所有目录已创建或已存在")