"""
学生成绩数据分析与可视化项目
=====================================
项目主题：学生考试成绩综合分析与可视化
适用场景：班级/年级考试成绩分析、学情分析、教师教学辅助工具
技术栈：Python + Pandas + Matplotlib + Seaborn

作者：AI Assistant
日期：2026-03-25
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib import font_manager as fm
from matplotlib.font_manager import FontProperties
import warnings
warnings.filterwarnings('ignore')

# 全局字体属性对象
CHINESE_FONT = None

# ============================================
# 第一部分：环境配置与中文显示设置
# ============================================

def setup_chinese_font():
    """
    设置中文字体，解决中文乱码问题
    使用系统可用的中文字体
    返回: FontProperties对象，用于后续绘图
    """
    global CHINESE_FONT
    import platform
    import matplotlib
    import os
    import shutil
    
    system = platform.system()
    
    # 清除matplotlib字体缓存
    cache_dir = matplotlib.get_cachedir()
    if os.path.exists(cache_dir):
        for item in os.listdir(cache_dir):
            if 'font' in item.lower():
                try:
                    item_path = os.path.join(cache_dir, item)
                    if os.path.isfile(item_path):
                        os.remove(item_path)
                except:
                    pass
    
    # 根据操作系统选择字体文件路径
    if system == 'Windows':
        font_paths = [
            'C:/Windows/Fonts/msyh.ttc',
            'C:/Windows/Fonts/simhei.ttf',
            'C:/Windows/Fonts/simsun.ttc',
        ]
    elif system == 'Darwin':
        font_paths = [
            '/System/Library/Fonts/PingFang.ttc',
            '/System/Library/Fonts/STHeiti Light.ttc',
        ]
    else:
        font_paths = [
            '/usr/share/fonts/truetype/wqy/wqy-microhei.ttc',
            '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',
        ]
    
    # 查找可用的字体文件
    selected_font_path = None
    for font_path in font_paths:
        if os.path.exists(font_path):
            selected_font_path = font_path
            break
    
    if selected_font_path:
        try:
            fm.fontManager.addfont(selected_font_path)
            CHINESE_FONT = FontProperties(fname=selected_font_path)
            font_name = CHINESE_FONT.get_name()
            
            plt.rcParams['font.family'] = 'sans-serif'
            plt.rcParams['font.sans-serif'] = [font_name, 'Microsoft YaHei', 'SimHei', 'SimSun']
            plt.rcParams['axes.unicode_minus'] = False
            
            print(f"✓ 字体设置完成: {font_name}")
        except Exception as e:
            print(f"⚠ 字体加载失败: {e}")
            CHINESE_FONT = None
    else:
        print("⚠ 未找到中文字体文件")
        CHINESE_FONT = None
    
    # 设置图表风格
    sns.set_style("whitegrid")
    
    return CHINESE_FONT

# ============================================
# 第二部分：数据读取与生成模块
# ============================================

def load_student_data(csv_file='学生成绩数据.csv'):
    """
    从CSV文件读取学生成绩数据
    如果文件不存在，则生成示例数据并保存为CSV
    
    CSV文件格式要求：
    学号,姓名,班级,性别,语文,数学,英语,物理,化学,生物
    """
    import os
    
    if os.path.exists(csv_file):
        # 从CSV文件读取数据
        df = pd.read_csv(csv_file, encoding='utf-8-sig')
        
        # 计算总分和平均分（如果CSV中没有）
        subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
        if '总分' not in df.columns:
            df['总分'] = df[subjects].sum(axis=1).round(1)
        if '平均分' not in df.columns:
            df['平均分'] = (df['总分'] / 6).round(1)
        
        print(f"✓ 从文件 [{csv_file}] 读取数据成功，共 {len(df)} 名学生")
        print(f"  - {df['班级'].value_counts().to_dict()}")
        return df
    else:
        print(f"⚠ 文件 [{csv_file}] 不存在，将生成示例数据...")
        df = generate_sample_data()
        # 保存示例数据到CSV
        df.to_csv(csv_file, index=False, encoding='utf-8-sig')
        print(f"✓ 示例数据已保存至: {csv_file}")
        print(f"  您可以编辑此文件后重新运行程序")
        return df

def generate_sample_data():
    """
    生成模拟学生成绩数据示例
    包含2个班级，每个班级40-50人
    字段：学号、姓名、班级、性别、各科成绩、总分、平均分
    """
    np.random.seed(42)  # 设置随机种子，保证结果可复现
    
    # 姓氏和名字库
    surnames = ['王', '李', '张', '刘', '陈', '杨', '黄', '赵', '周', '吴', 
                '徐', '孙', '马', '朱', '胡', '郭', '何', '高', '林', '罗',
                '郑', '梁', '谢', '宋', '唐', '许', '韩', '冯', '邓', '曹']
    names = ['伟', '芳', '娜', '敏', '静', '秀英', '丽', '强', '磊', '军',
             '洋', '勇', '艳', '杰', '娟', '涛', '明', '超', '秀兰', '霞',
             '平', '刚', '桂英', '文', '辉', '鑫', '宇', '博', '浩', '然',
             '思', '雨', '欣', '怡', '佳', '琪', '雪', '婷', '晨', '曦']
    
    data = []
    student_id = 2024001
    
    # 生成2个班级的数据
    for class_num in [1, 2]:
        class_name = f"高三({class_num})班"
        # 每个班级40-50人
        num_students = np.random.randint(40, 51)
        
        for i in range(num_students):
            # 生成姓名
            name = np.random.choice(surnames) + np.random.choice(names)
            # 性别
            gender = np.random.choice(['男', '女'], p=[0.52, 0.48])
            
            # 生成各科成绩（模拟真实考试分布）
            # 语文：平均分85，标准差12
            chinese = np.clip(np.random.normal(85, 12), 30, 100).round(1)
            # 数学：平均分78，标准差15（分化较大）
            math = np.clip(np.random.normal(78, 15), 20, 100).round(1)
            # 英语：平均分82，标准差13
            english = np.clip(np.random.normal(82, 13), 30, 100).round(1)
            # 物理：平均分75，标准差14
            physics = np.clip(np.random.normal(75, 14), 20, 100).round(1)
            # 化学：平均分80，标准差12
            chemistry = np.clip(np.random.normal(80, 12), 30, 100).round(1)
            # 生物：平均分83，标准差11
            biology = np.clip(np.random.normal(83, 11), 30, 100).round(1)
            
            # 计算总分和平均分
            total = round(chinese + math + english + physics + chemistry + biology, 1)
            average = round(total / 6, 1)
            
            data.append({
                '学号': str(student_id),
                '姓名': name,
                '班级': class_name,
                '性别': gender,
                '语文': chinese,
                '数学': math,
                '英语': english,
                '物理': physics,
                '化学': chemistry,
                '生物': biology,
                '总分': total,
                '平均分': average
            })
            
            student_id += 1
    
    df = pd.DataFrame(data)
    print(f"✓ 示例数据生成完成，共 {len(df)} 名学生")
    print(f"  - {df['班级'].value_counts().to_dict()}")
    return df

# ============================================
# 第三部分：数据查看与清洗模块
# ============================================

def explore_data(df):
    """
    数据探索与查看
    """
    print("\n" + "="*60)
    print("【数据概览】")
    print("="*60)
    
    print(f"\n数据形状：{df.shape[0]} 行 × {df.shape[1]} 列")
    print(f"\n列名：{list(df.columns)}")
    
    print("\n前5行数据：")
    print(df.head())
    
    print("\n数据类型：")
    print(df.dtypes)
    
    print("\n基本统计信息：")
    print(df.describe())
    
    print("\n缺失值统计：")
    print(df.isnull().sum())
    
    print("\n班级分布：")
    print(df['班级'].value_counts())
    
    print("\n性别分布：")
    print(df['性别'].value_counts())

def clean_data(df):
    """
    数据清洗
    """
    print("\n" + "="*60)
    print("【数据清洗】")
    print("="*60)
    
    # 检查并处理缺失值
    if df.isnull().sum().sum() > 0:
        df = df.dropna()
        print(f"✓ 已删除包含缺失值的行，剩余 {len(df)} 条记录")
    else:
        print("✓ 数据无缺失值")
    
    # 检查并处理重复值
    duplicates = df.duplicated().sum()
    if duplicates > 0:
        df = df.drop_duplicates()
        print(f"✓ 已删除 {duplicates} 条重复记录")
    else:
        print("✓ 数据无重复记录")
    
    # 检查成绩范围是否合理
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    for subject in subjects:
        invalid = df[(df[subject] < 0) | (df[subject] > 100)]
        if len(invalid) > 0:
            print(f"⚠ 发现 {len(invalid)} 条 {subject} 成绩异常记录")
    
    print("✓ 数据清洗完成")
    return df

# ============================================
# 第四部分：指标计算模块
# ============================================

def calculate_overall_stats(df):
    """
    计算整体成绩概况
    """
    print("\n" + "="*60)
    print("【整体成绩概况】")
    print("="*60)
    
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    stats = {}
    
    for subject in subjects:
        scores = df[subject]
        stats[subject] = {
            '平均分': round(scores.mean(), 2),
            '最高分': scores.max(),
            '最低分': scores.min(),
            '标准差': round(scores.std(), 2),
            '及格率': round((scores >= 60).sum() / len(scores) * 100, 2),
            '优秀率': round((scores >= 85).sum() / len(scores) * 100, 2)
        }
    
    stats_df = pd.DataFrame(stats).T
    print("\n各科成绩统计：")
    print(stats_df)
    
    # 总分统计
    total_stats = {
        '平均分': round(df['总分'].mean(), 2),
        '最高分': df['总分'].max(),
        '最低分': df['总分'].min(),
        '标准差': round(df['总分'].std(), 2)
    }
    
    print("\n总分统计：")
    for key, value in total_stats.items():
        print(f"  {key}: {value}")
    
    return stats_df, total_stats

def analyze_score_segments(df):
    """
    分析总分分数段分布
    """
    print("\n" + "="*60)
    print("【总分分数段分布】")
    print("="*60)
    
    # 定义分数段
    bins = [0, 360, 420, 480, 540, 600]
    labels = ['不及格(<360)', '及格(360-420)', '良好(420-480)', '优秀(480-540)', '卓越(540+)']
    
    df['分数段'] = pd.cut(df['总分'], bins=bins, labels=labels, right=False)
    segment_counts = df['分数段'].value_counts().sort_index()
    segment_percent = (segment_counts / len(df) * 100).round(2)
    
    segment_df = pd.DataFrame({
        '人数': segment_counts,
        '占比(%)': segment_percent
    })
    
    print("\n分数段统计：")
    print(segment_df)
    
    return segment_df

def identify_special_students(df):
    """
    识别特殊学生群体
    """
    print("\n" + "="*60)
    print("【特殊学生群体分析】")
    print("="*60)
    
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    # 1. 高分段学生（总分前10%）
    top_percentile = df['总分'].quantile(0.9)
    high_score_students = df[df['总分'] >= top_percentile].sort_values('总分', ascending=False)
    print(f"\n【高分段学生】（总分≥{top_percentile:.1f}，共{len(high_score_students)}人）")
    print(high_score_students[['学号', '姓名', '班级', '总分', '平均分']].head(10))
    
    # 2. 待进步学生（总分后10%）
    low_percentile = df['总分'].quantile(0.1)
    low_score_students = df[df['总分'] <= low_percentile].sort_values('总分')
    print(f"\n【待进步学生】（总分≤{low_percentile:.1f}，共{len(low_score_students)}人）")
    print(low_score_students[['学号', '姓名', '班级', '总分', '平均分']].head(10))
    
    # 3. 偏科学生（某科成绩与平均分相差超过20分）
    biased_students = []
    for idx, row in df.iterrows():
        avg = row['平均分']
        for subject in subjects:
            if abs(row[subject] - avg) > 20:
                biased_students.append({
                    '学号': row['学号'],
                    '姓名': row['姓名'],
                    '班级': row['班级'],
                    '科目': subject,
                    '成绩': row[subject],
                    '个人平均': avg,
                    '差距': round(row[subject] - avg, 1)
                })
    
    biased_df = pd.DataFrame(biased_students)
    if len(biased_df) > 0:
        print(f"\n【偏科学生】（共发现{len(biased_df)}人次偏科情况）")
        print(biased_df.head(15))
    else:
        print("\n【偏科学生】未发现明显偏科学生")
    
    return high_score_students, low_score_students, biased_df

# ============================================
# 第五部分：可视化模块
# ============================================

def apply_chinese_font(ax, title=None, xlabel=None, ylabel=None, xticklabels=None):
    """
    在坐标轴上应用中文字体
    """
    global CHINESE_FONT
    if CHINESE_FONT is None:
        return
    
    if title:
        ax.set_title(title, fontproperties=CHINESE_FONT, fontsize=14, fontweight='bold')
    if xlabel:
        ax.set_xlabel(xlabel, fontproperties=CHINESE_FONT, fontsize=12)
    if ylabel:
        ax.set_ylabel(ylabel, fontproperties=CHINESE_FONT, fontsize=12)
    if xticklabels:
        ax.set_xticklabels(xticklabels, fontproperties=CHINESE_FONT)
    
    for label in ax.get_xticklabels():
        label.set_fontproperties(CHINESE_FONT)
    for label in ax.get_yticklabels():
        label.set_fontproperties(CHINESE_FONT)

def plot_subject_distribution(df):
    """
    绘制各科成绩分布图（直方图和箱线图）
    """
    print("\n" + "="*60)
    print("【生成各科成绩分布图】")
    print("="*60)
    
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    # 创建子图
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    axes = axes.flatten()
    
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD']
    
    for idx, subject in enumerate(subjects):
        ax = axes[idx]
        
        # 绘制直方图和密度曲线
        sns.histplot(df[subject], kde=True, bins=15, color=colors[idx], ax=ax, alpha=0.7)
        
        # 添加均值线
        mean_val = df[subject].mean()
        ax.axvline(mean_val, color='red', linestyle='--', linewidth=2)
        
        ax.set_title(f'{subject}成绩分布', fontproperties=CHINESE_FONT, fontsize=14, fontweight='bold')
        ax.set_xlabel('分数', fontproperties=CHINESE_FONT, fontsize=12)
        ax.set_ylabel('人数', fontproperties=CHINESE_FONT, fontsize=12)
        
        # 设置图例
        legend = ax.legend([f'均值: {mean_val:.1f}'], prop=CHINESE_FONT)
        
        ax.set_xlim(0, 100)
        
        # 应用字体到刻度标签
        for label in ax.get_xticklabels():
            label.set_fontproperties(CHINESE_FONT)
        for label in ax.get_yticklabels():
            label.set_fontproperties(CHINESE_FONT)
    
    fig.suptitle('各科成绩分布直方图', fontproperties=CHINESE_FONT, fontsize=16, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig('各科成绩分布直方图.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✓ 已保存：各科成绩分布直方图.png")
    
    # 绘制箱线图
    fig, ax = plt.subplots(figsize=(14, 8))
    
    subject_data = [df[subject] for subject in subjects]
    bp = ax.boxplot(subject_data, labels=subjects, patch_artist=True)
    
    # 设置箱线图颜色
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    
    ax.set_title('各科成绩箱线图对比', fontproperties=CHINESE_FONT, fontsize=16, fontweight='bold')
    ax.set_xlabel('科目', fontproperties=CHINESE_FONT, fontsize=12)
    ax.set_ylabel('分数', fontproperties=CHINESE_FONT, fontsize=12)
    ax.set_ylim(0, 100)
    ax.grid(True, alpha=0.3)
    
    # 应用字体到刻度标签
    for label in ax.get_xticklabels():
        label.set_fontproperties(CHINESE_FONT)
    for label in ax.get_yticklabels():
        label.set_fontproperties(CHINESE_FONT)
    
    plt.tight_layout()
    plt.savefig('各科成绩箱线图.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✓ 已保存：各科成绩箱线图.png")

def plot_correlation_heatmap(df):
    """
    绘制各科成绩相关性热力图
    """
    print("\n" + "="*60)
    print("【生成各科相关性热力图】")
    print("="*60)
    
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    corr_matrix = df[subjects].corr()
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # 绘制热力图
    hm = sns.heatmap(corr_matrix, annot=True, cmap='RdYlBu_r', center=0,
                square=True, linewidths=1, cbar_kws={"shrink": .8},
                fmt='.2f', ax=ax)
    
    ax.set_title('各科成绩相关性热力图', fontproperties=CHINESE_FONT, fontsize=16, fontweight='bold')
    
    # 应用字体到刻度标签
    for label in ax.get_xticklabels():
        label.set_fontproperties(CHINESE_FONT)
        label.set_rotation(0)
    for label in ax.get_yticklabels():
        label.set_fontproperties(CHINESE_FONT)
        label.set_rotation(0)
    
    plt.tight_layout()
    plt.savefig('各科成绩相关性热力图.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✓ 已保存：各科成绩相关性热力图.png")
    
    # 找出相关性最强的科目对
    corr_pairs = []
    for i in range(len(subjects)):
        for j in range(i+1, len(subjects)):
            corr_pairs.append((subjects[i], subjects[j], corr_matrix.iloc[i, j]))
    
    corr_pairs.sort(key=lambda x: abs(x[2]), reverse=True)
    print("\n相关性最强的科目对（Top 5）：")
    for i, (sub1, sub2, corr) in enumerate(corr_pairs[:5], 1):
        print(f"  {i}. {sub1} - {sub2}: {corr:.3f}")
    
    return corr_matrix

def plot_class_comparison(df):
    """
    绘制班级成绩对比图
    """
    print("\n" + "="*60)
    print("【生成班级成绩对比图】")
    print("="*60)
    
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    # 1. 各科平均分对比
    class_subject_avg = df.groupby('班级')[subjects].mean()
    
    fig, ax = plt.subplots(figsize=(14, 8))
    
    x = np.arange(len(subjects))
    width = 0.35
    
    class1_avg = class_subject_avg.loc['高三(1)班'].values
    class2_avg = class_subject_avg.loc['高三(2)班'].values
    
    bars1 = ax.bar(x - width/2, class1_avg, width, label='高三(1)班', color='#4ECDC4', alpha=0.8)
    bars2 = ax.bar(x + width/2, class2_avg, width, label='高三(2)班', color='#FF6B6B', alpha=0.8)
    
    # 添加数值标签
    for bar in bars1:
        height = bar.get_height()
        ax.annotate(f'{height:.1f}',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=9)
    
    for bar in bars2:
        height = bar.get_height()
        ax.annotate(f'{height:.1f}',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=9)
    
    ax.set_xlabel('科目', fontproperties=CHINESE_FONT, fontsize=12)
    ax.set_ylabel('平均分', fontproperties=CHINESE_FONT, fontsize=12)
    ax.set_title('各班各科平均分对比', fontproperties=CHINESE_FONT, fontsize=16, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(subjects, fontproperties=CHINESE_FONT)
    ax.legend(prop=CHINESE_FONT)
    ax.set_ylim(0, 100)
    ax.grid(True, alpha=0.3, axis='y')
    
    for label in ax.get_xticklabels():
        label.set_fontproperties(CHINESE_FONT)
    for label in ax.get_yticklabels():
        label.set_fontproperties(CHINESE_FONT)
    
    plt.tight_layout()
    plt.savefig('班级各科平均分对比.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✓ 已保存：班级各科平均分对比.png")
    
    # 2. 总分对比
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    
    # 总分箱线图
    class_total_data = [df[df['班级'] == '高三(1)班']['总分'], 
                        df[df['班级'] == '高三(2)班']['总分']]
    bp = axes[0].boxplot(class_total_data, labels=['高三(1)班', '高三(2)班'], patch_artist=True)
    bp['boxes'][0].set_facecolor('#4ECDC4')
    bp['boxes'][1].set_facecolor('#FF6B6B')
    axes[0].set_title('各班总分箱线图对比', fontproperties=CHINESE_FONT, fontsize=14, fontweight='bold')
    axes[0].set_ylabel('总分', fontproperties=CHINESE_FONT, fontsize=12)
    axes[0].grid(True, alpha=0.3)
    
    for label in axes[0].get_xticklabels():
        label.set_fontproperties(CHINESE_FONT)
    for label in axes[0].get_yticklabels():
        label.set_fontproperties(CHINESE_FONT)
    
    # 总分平均分柱状图
    class_total_avg = df.groupby('班级')['总分'].mean()
    bars = axes[1].bar(class_total_avg.index, class_total_avg.values, 
                       color=['#4ECDC4', '#FF6B6B'], alpha=0.8)
    axes[1].set_title('各班总分平均分对比', fontproperties=CHINESE_FONT, fontsize=14, fontweight='bold')
    axes[1].set_ylabel('平均分', fontproperties=CHINESE_FONT, fontsize=12)
    
    for bar in bars:
        height = bar.get_height()
        axes[1].annotate(f'{height:.1f}',
                        xy=(bar.get_x() + bar.get_width() / 2, height),
                        xytext=(0, 3),
                        textcoords="offset points",
                        ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    axes[1].grid(True, alpha=0.3, axis='y')
    
    for label in axes[1].get_xticklabels():
        label.set_fontproperties(CHINESE_FONT)
    for label in axes[1].get_yticklabels():
        label.set_fontproperties(CHINESE_FONT)
    
    plt.tight_layout()
    plt.savefig('班级总分对比.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✓ 已保存：班级总分对比.png")
    
    # 打印详细对比数据
    print("\n班级成绩详细对比：")
    print(class_subject_avg.round(2))
    print(f"\n总分平均分对比：")
    for cls, avg in class_total_avg.items():
        print(f"  {cls}: {avg:.2f}")

def plot_gender_comparison(df):
    """
    绘制性别成绩对比图
    """
    print("\n" + "="*60)
    print("【生成性别成绩对比图】")
    print("="*60)
    
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    # 计算性别平均分
    gender_subject_avg = df.groupby('性别')[subjects].mean()
    
    fig, ax = plt.subplots(figsize=(14, 8))
    
    x = np.arange(len(subjects))
    width = 0.35
    
    male_avg = gender_subject_avg.loc['男'].values
    female_avg = gender_subject_avg.loc['女'].values
    
    bars1 = ax.bar(x - width/2, male_avg, width, label='男生', color='#45B7D1', alpha=0.8)
    bars2 = ax.bar(x + width/2, female_avg, width, label='女生', color='#FF69B4', alpha=0.8)
    
    # 添加数值标签
    for bar in bars1:
        height = bar.get_height()
        ax.annotate(f'{height:.1f}',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=9)
    
    for bar in bars2:
        height = bar.get_height()
        ax.annotate(f'{height:.1f}',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=9)
    
    ax.set_xlabel('科目', fontproperties=CHINESE_FONT, fontsize=12)
    ax.set_ylabel('平均分', fontproperties=CHINESE_FONT, fontsize=12)
    ax.set_title('男女生各科平均分对比', fontproperties=CHINESE_FONT, fontsize=16, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(subjects, fontproperties=CHINESE_FONT)
    ax.legend(prop=CHINESE_FONT)
    ax.set_ylim(0, 100)
    ax.grid(True, alpha=0.3, axis='y')
    
    for label in ax.get_xticklabels():
        label.set_fontproperties(CHINESE_FONT)
    for label in ax.get_yticklabels():
        label.set_fontproperties(CHINESE_FONT)
    
    plt.tight_layout()
    plt.savefig('性别成绩对比.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✓ 已保存：性别成绩对比.png")
    
    # 总分对比
    gender_total = df.groupby('性别')['总分'].agg(['mean', 'std', 'count'])
    print("\n男女生总分统计对比：")
    print(gender_total.round(2))

def plot_score_segments_pie(df):
    """
    绘制总分分数段饼图
    """
    print("\n" + "="*60)
    print("【生成总分分数段饼图】")
    print("="*60)
    
    # 定义分数段
    bins = [0, 360, 420, 480, 540, 600]
    labels = ['不及格\n(<360)', '及格\n(360-420)', '良好\n(420-480)', '优秀\n(480-540)', '卓越\n(540+)']
    colors = ['#FF6B6B', '#FFA07A', '#FFD93D', '#6BCB77', '#4D96FF']
    
    df['分数段'] = pd.cut(df['总分'], bins=bins, labels=labels, right=False)
    segment_counts = df['分数段'].value_counts().sort_index()
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    
    # 饼图
    wedges, texts, autotexts = ax1.pie(segment_counts, labels=labels, autopct='%1.1f%%',
                                        colors=colors, startangle=90,
                                        textprops={'fontproperties': CHINESE_FONT, 'fontsize': 11})
    ax1.set_title('总分分数段分布饼图', fontproperties=CHINESE_FONT, fontsize=16, fontweight='bold')
    
    # 美化百分比文字
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(12)
    
    # 柱状图
    bars = ax2.bar(range(len(segment_counts)), segment_counts.values, color=colors, alpha=0.8)
    ax2.set_xticks(range(len(labels)))
    ax2.set_xticklabels(labels, fontproperties=CHINESE_FONT, rotation=15, ha='right')
    ax2.set_ylabel('人数', fontproperties=CHINESE_FONT, fontsize=12)
    ax2.set_title('总分分数段人数分布', fontproperties=CHINESE_FONT, fontsize=16, fontweight='bold')
    ax2.grid(True, alpha=0.3, axis='y')
    
    # 添加数值标签
    for bar in bars:
        height = bar.get_height()
        ax2.annotate(f'{int(height)}人',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontproperties=CHINESE_FONT, fontsize=11, fontweight='bold')
    
    for label in ax2.get_xticklabels():
        label.set_fontproperties(CHINESE_FONT)
    for label in ax2.get_yticklabels():
        label.set_fontproperties(CHINESE_FONT)
    
    plt.tight_layout()
    plt.savefig('总分分数段分布.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✓ 已保存：总分分数段分布.png")

def plot_comprehensive_dashboard(df):
    """
    绘制综合分析仪表板
    """
    print("\n" + "="*60)
    print("【生成综合分析仪表板】")
    print("="*60)
    
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    fig = plt.figure(figsize=(20, 16))
    gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)
    
    # 1. 各科平均分雷达图
    ax1 = fig.add_subplot(gs[0, 0], projection='polar')
    angles = np.linspace(0, 2 * np.pi, len(subjects), endpoint=False).tolist()
    angles += angles[:1]
    
    avg_scores = [df[sub].mean() for sub in subjects]
    avg_scores += avg_scores[:1]
    
    ax1.plot(angles, avg_scores, 'o-', linewidth=2, color='#4ECDC4')
    ax1.fill(angles, avg_scores, alpha=0.25, color='#4ECDC4')
    ax1.set_xticks(angles[:-1])
    ax1.set_xticklabels(subjects, fontproperties=CHINESE_FONT)
    ax1.set_ylim(0, 100)
    ax1.set_title('各科平均分雷达图', fontproperties=CHINESE_FONT, fontsize=12, fontweight='bold', pad=20)
    
    # 2. 班级人数分布
    ax2 = fig.add_subplot(gs[0, 1])
    class_counts = df['班级'].value_counts()
    colors = ['#4ECDC4', '#FF6B6B']
    wedges, texts, autotexts = ax2.pie(class_counts, labels=class_counts.index, 
                                        autopct='%1.1f%%', colors=colors, startangle=90,
                                        textprops={'fontproperties': CHINESE_FONT})
    ax2.set_title('班级人数分布', fontproperties=CHINESE_FONT, fontsize=12, fontweight='bold')
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    # 3. 性别比例
    ax3 = fig.add_subplot(gs[0, 2])
    gender_counts = df['性别'].value_counts()
    colors_gender = ['#45B7D1', '#FF69B4']
    wedges, texts, autotexts = ax3.pie(gender_counts, labels=gender_counts.index, 
                                        autopct='%1.1f%%', colors=colors_gender, startangle=90,
                                        textprops={'fontproperties': CHINESE_FONT})
    ax3.set_title('性别比例分布', fontproperties=CHINESE_FONT, fontsize=12, fontweight='bold')
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    # 4. 各科及格率对比
    ax4 = fig.add_subplot(gs[1, 0])
    pass_rates = [(df[sub] >= 60).mean() * 100 for sub in subjects]
    bars = ax4.barh(subjects, pass_rates, color='#6BCB77', alpha=0.8)
    ax4.set_xlabel('及格率 (%)', fontproperties=CHINESE_FONT, fontsize=10)
    ax4.set_title('各科及格率', fontproperties=CHINESE_FONT, fontsize=12, fontweight='bold')
    ax4.set_xlim(0, 100)
    ax4.set_yticklabels(subjects, fontproperties=CHINESE_FONT)
    for i, (bar, rate) in enumerate(zip(bars, pass_rates)):
        ax4.text(rate + 1, i, f'{rate:.1f}%', va='center', fontsize=9)
    for label in ax4.get_yticklabels():
        label.set_fontproperties(CHINESE_FONT)
    for label in ax4.get_xticklabels():
        label.set_fontproperties(CHINESE_FONT)
    
    # 5. 各科优秀率对比
    ax5 = fig.add_subplot(gs[1, 1])
    excellent_rates = [(df[sub] >= 85).mean() * 100 for sub in subjects]
    bars = ax5.barh(subjects, excellent_rates, color='#FFD93D', alpha=0.8)
    ax5.set_xlabel('优秀率 (%)', fontproperties=CHINESE_FONT, fontsize=10)
    ax5.set_title('各科优秀率', fontproperties=CHINESE_FONT, fontsize=12, fontweight='bold')
    ax5.set_xlim(0, 100)
    ax5.set_yticklabels(subjects, fontproperties=CHINESE_FONT)
    for i, (bar, rate) in enumerate(zip(bars, excellent_rates)):
        ax5.text(rate + 1, i, f'{rate:.1f}%', va='center', fontsize=9)
    for label in ax5.get_yticklabels():
        label.set_fontproperties(CHINESE_FONT)
    for label in ax5.get_xticklabels():
        label.set_fontproperties(CHINESE_FONT)
    
    # 6. 总分分布直方图
    ax6 = fig.add_subplot(gs[1, 2])
    ax6.hist(df['总分'], bins=20, color='#96CEB4', alpha=0.8, edgecolor='white')
    ax6.axvline(df['总分'].mean(), color='red', linestyle='--', linewidth=2)
    ax6.set_xlabel('总分', fontproperties=CHINESE_FONT, fontsize=10)
    ax6.set_ylabel('人数', fontproperties=CHINESE_FONT, fontsize=10)
    ax6.set_title('总分分布直方图', fontproperties=CHINESE_FONT, fontsize=12, fontweight='bold')
    ax6.legend([f'均值: {df["总分"].mean():.1f}'], prop=CHINESE_FONT)
    for label in ax6.get_xticklabels():
        label.set_fontproperties(CHINESE_FONT)
    for label in ax6.get_yticklabels():
        label.set_fontproperties(CHINESE_FONT)
    
    # 7. 班级总分分布小提琴图
    ax7 = fig.add_subplot(gs[2, :])
    class_data = [df[df['班级'] == cls]['总分'].values for cls in df['班级'].unique()]
    parts = ax7.violinplot(class_data, positions=[1, 2], showmeans=True, showmedians=True)
    
    for pc, color in zip(parts['bodies'], ['#4ECDC4', '#FF6B6B']):
        pc.set_facecolor(color)
        pc.set_alpha(0.7)
    
    ax7.set_xticks([1, 2])
    ax7.set_xticklabels(df['班级'].unique(), fontproperties=CHINESE_FONT)
    ax7.set_ylabel('总分', fontproperties=CHINESE_FONT, fontsize=12)
    ax7.set_title('各班总分分布小提琴图', fontproperties=CHINESE_FONT, fontsize=14, fontweight='bold')
    ax7.grid(True, alpha=0.3, axis='y')
    for label in ax7.get_xticklabels():
        label.set_fontproperties(CHINESE_FONT)
    for label in ax7.get_yticklabels():
        label.set_fontproperties(CHINESE_FONT)
    
    fig.suptitle('学生成绩综合分析仪表板', fontproperties=CHINESE_FONT, fontsize=18, fontweight='bold', y=0.98)
    
    plt.savefig('综合分析仪表板.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✓ 已保存：综合分析仪表板.png")

# ============================================
# 第六部分：成绩分析总结与教学建议
# ============================================

def generate_analysis_report(df, stats_df, total_stats, segment_df):
    """
    生成成绩分析总结与教学建议
    """
    print("\n" + "="*70)
    print("【成绩分析总结与教学建议】")
    print("="*70)
    
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    # 计算关键指标
    total_mean = df['总分'].mean()
    total_max = df['总分'].max()
    total_min = df['总分'].min()
    
    # 找出最高和最低的科目
    subject_means = {sub: df[sub].mean() for sub in subjects}
    best_subject = max(subject_means, key=subject_means.get)
    worst_subject = min(subject_means, key=subject_means.get)
    
    # 班级对比
    class_avg = df.groupby('班级')['总分'].mean()
    better_class = class_avg.idxmax()
    
    # 性别对比
    gender_avg = df.groupby('性别')['总分'].mean()
    
    # 分数段
    excellent_count = len(df[df['总分'] >= 480])
    fail_count = len(df[df['总分'] < 360])
    
    report = f"""
╔══════════════════════════════════════════════════════════════════════╗
║                    学生成绩分析报告                                    ║
║                    统计日期：2026年3月25日                            ║
╚══════════════════════════════════════════════════════════════════════╝

一、整体成绩概况
────────────────────────────────────────────────────────────────────────
  • 参考人数：{len(df)} 人（{df['班级'].nunique()}个班级）
  • 总分平均分：{total_mean:.2f} 分
  • 总分最高分：{total_max:.1f} 分
  • 总分最低分：{total_min:.1f} 分
  • 分数极差：{total_max - total_min:.1f} 分

  各科成绩排名：
"""
    
    sorted_subjects = sorted(subject_means.items(), key=lambda x: x[1], reverse=True)
    for i, (sub, score) in enumerate(sorted_subjects, 1):
        report += f"    {i}. {sub}: {score:.2f} 分\n"
    
    report += f"""
二、成绩分布情况
────────────────────────────────────────────────────────────────────────
  • 优秀人数（≥480分）：{excellent_count} 人，占比 {excellent_count/len(df)*100:.1f}%
  • 不及格人数（<360分）：{fail_count} 人，占比 {fail_count/len(df)*100:.1f}%
  
  优势科目：{best_subject}（平均分 {subject_means[best_subject]:.2f} 分）
  薄弱科目：{worst_subject}（平均分 {subject_means[worst_subject]:.2f} 分）
  两科差距：{subject_means[best_subject] - subject_means[worst_subject]:.2f} 分

三、班级对比分析
────────────────────────────────────────────────────────────────────────
"""
    
    for cls, avg in class_avg.items():
        report += f"  • {cls}：平均分 {avg:.2f} 分\n"
    
    report += f"""
  表现较好的班级：{better_class}
  两班平均分差距：{abs(class_avg.iloc[0] - class_avg.iloc[1]):.2f} 分

四、性别差异分析
────────────────────────────────────────────────────────────────────────
  • 男生平均分：{gender_avg.get('男', 0):.2f} 分
  • 女生平均分：{gender_avg.get('女', 0):.2f} 分
  • 差距：{abs(gender_avg.get('男', 0) - gender_avg.get('女', 0)):.2f} 分

五、教学建议
────────────────────────────────────────────────────────────────────────

【针对薄弱科目 - {worst_subject}】
  1. 加强基础知识的系统复习，建立知识框架
  2. 增加课堂互动，提高学生学习兴趣
  3. 针对低分学生开展课后辅导
  4. 分析历年试题，把握命题规律

【针对班级差异】
  1. 组织班级间教学经验交流活动
  2. {better_class}分享优秀教学方法
  3. 关注落后班级的学情，提供针对性支持

【针对分层教学】
  1. 尖子生培养：为高分段学生提供拓展性学习资源
  2. 中等生提升：重点突破，争取进入优秀行列
  3. 后进生帮扶：建立"一对一"帮扶机制，夯实基础

【针对偏科学生】
  1. 建立偏科学生档案，跟踪分析
  2. 制定个性化补弱计划
  3. 加强家校沟通，形成教育合力

【综合建议】
  1. 加强学科间协作，关注学生全面发展
  2. 定期开展学情分析，及时调整教学策略
  3. 关注学生心理健康，减轻考试压力
  4. 建立激励机制，激发学生学习动力

═══════════════════════════════════════════════════════════════════════
                          报告生成完毕
═══════════════════════════════════════════════════════════════════════
"""
    
    print(report)
    
    # 保存报告到文件
    with open('成绩分析报告.txt', 'w', encoding='utf-8') as f:
        f.write(report)
    print("✓ 分析报告已保存至：成绩分析报告.txt")

# ============================================
# 主程序入口
# ============================================

def main():
    """
    主函数：执行完整的成绩分析流程
    """
    print("\n" + "="*70)
    print("       学生成绩数据分析与可视化系统")
    print("       Student Grade Analysis & Visualization")
    print("="*70)
    
    # 1. 设置中文字体
    setup_chinese_font()

    # 2. 读取数据（从CSV文件或生成示例数据）
    df = load_student_data('学生成绩数据.csv')
    
    # 3. 数据探索
    explore_data(df)
    
    # 4. 数据清洗
    df = clean_data(df)
    
    # 5. 计算统计指标
    stats_df, total_stats = calculate_overall_stats(df)
    segment_df = analyze_score_segments(df)
    
    # 6. 识别特殊学生群体
    high_score, low_score, biased = identify_special_students(df)
    
    # 7. 生成可视化图表
    plot_subject_distribution(df)
    plot_correlation_heatmap(df)
    plot_class_comparison(df)
    plot_gender_comparison(df)
    plot_score_segments_pie(df)
    plot_comprehensive_dashboard(df)
    
    # 8. 生成分析报告
    generate_analysis_report(df, stats_df, total_stats, segment_df)
    
    print("\n" + "="*70)
    print("       分析完成！所有图表和报告已保存。")
    print("="*70)
    
    return df

if __name__ == "__main__":
    df = main()
