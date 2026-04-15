import matplotlib.pyplot as plt
import matplotlib
import seaborn as sns
import pandas as pd
import numpy as np

print("="*60)
print("测试字体修复效果")
print("="*60)

# 导入并调用修复后的字体设置函数
from student_grade_analysis import setup_chinese_font
chinese_font = setup_chinese_font()

print("\n修复后的字体配置:")
print(f"  font.family: {plt.rcParams['font.family']}")
print(f"  font.sans-serif (前3个): {plt.rcParams['font.sans-serif'][:3]}")
print(f"  axes.unicode_minus: {plt.rcParams['axes.unicode_minus']}")

# 测试1: 基础matplotlib绘图
print("\n[测试1] 基础Matplotlib绘图...")
plt.figure(figsize=(8, 4))
plt.plot([1, 2, 3, 4, 5], [85, 78, 92, 88, 95], marker='o', linewidth=2, color='#4ECDC4')
plt.title('学生成绩趋势图 - Matplotlib', fontsize=14, fontweight='bold')
plt.xlabel('考试次数')
plt.ylabel('分数')
plt.grid(True, alpha=0.3)
plt.savefig('test1_matplotlib.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ 已生成: test1_matplotlib.png")

# 测试2: Seaborn绘图
print("\n[测试2] Seaborn绘图...")
np.random.seed(42)
data = pd.DataFrame({
    '班级': ['高三(1)班']*50 + ['高三(2)班']*50,
    '数学成绩': np.concatenate([np.random.normal(78, 12, 50), np.random.normal(82, 10, 50)])
})

plt.figure(figsize=(8, 5))
sns.histplot(data=data, x='数学成绩', hue='班级', kde=True, bins=15)
plt.title('数学成绩分布 - Seaborn', fontsize=14, fontweight='bold')
plt.xlabel('分数')
plt.ylabel('人数')
plt.savefig('test2_seaborn.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ 已生成: test2_seaborn.png")

# 测试3: 箱线图（包含中文标签）
print("\n[测试3] 箱线图...")
subjects = ['语文', '数学', '英语', '物理']
data = {sub: np.random.normal(80, 10, 100) for sub in subjects}
df = pd.DataFrame(data)

plt.figure(figsize=(10, 6))
df.boxplot()
plt.title('各科成绩箱线图对比', fontsize=14, fontweight='bold')
plt.xlabel('科目')
plt.ylabel('分数')
plt.grid(True, alpha=0.3, axis='y')
plt.savefig('test3_boxplot.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ 已生成: test3_boxplot.png")

# 测试4: 热力图
print("\n[测试4] 相关性热力图...")
corr = df.corr()
plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, cmap='RdYlBu_r', center=0, fmt='.2f')
plt.title('各科成绩相关性热力图', fontsize=14, fontweight='bold')
plt.savefig('test4_heatmap.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ 已生成: test4_heatmap.png")

print("\n" + "="*60)
print("✓ 所有测试图片已生成！")
print("请检查生成的PNG文件，确认中文显示正常（无方框/乱码）")
print("="*60)
