import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import os

print("=" * 60)
print("检查系统字体")
print("=" * 60)

font_files = [
    'C:/Windows/Fonts/msyh.ttc',
    'C:/Windows/Fonts/msyhbd.ttc',
    'C:/Windows/Fonts/simhei.ttf',
    'C:/Windows/Fonts/simsun.ttc',
]

print("\n检查字体文件是否存在：")
for font_file in font_files:
    exists = os.path.exists(font_file)
    print(f"  {font_file}: {'✓ 存在' if exists else '✗ 不存在'}")

print("\n" + "=" * 60)
print("测试方法1: 直接使用字体文件路径")
print("=" * 60)

font_path = 'C:/Windows/Fonts/msyh.ttc'
if os.path.exists(font_path):
    font_prop = fm.FontProperties(fname=font_path)
    print(f"字体属性: {font_prop.get_name()}")
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(['语文', '数学', '英语', '物理'], [85, 78, 82, 75], 
           color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])
    ax.set_title('测试中文字体显示 - 方法1', fontsize=16, fontweight='bold', fontproperties=font_prop)
    ax.set_xlabel('科目', fontsize=12, fontproperties=font_prop)
    ax.set_ylabel('分数', fontsize=12, fontproperties=font_prop)
    ax.set_xticklabels(['语文', '数学', '英语', '物理'], fontproperties=font_prop)
    
    for i, v in enumerate([85, 78, 82, 75]):
        ax.text(i, v + 1, str(v), ha='center', fontsize=12, fontproperties=font_prop)
    
    plt.tight_layout()
    plt.savefig('test_method1.png', dpi=150, bbox_inches='tight')
    print("✓ 方法1图片已保存: test_method1.png")
    plt.close()

print("\n" + "=" * 60)
print("测试方法2: 全局设置字体")
print("=" * 60)

plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'SimSun']
plt.rcParams['axes.unicode_minus'] = False

fig, ax = plt.subplots(figsize=(10, 6))
ax.bar(['语文', '数学', '英语', '物理'], [85, 78, 82, 75], 
       color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])
ax.set_title('测试中文字体显示 - 方法2', fontsize=16, fontweight='bold')
ax.set_xlabel('科目', fontsize=12)
ax.set_ylabel('分数', fontsize=12)

for i, v in enumerate([85, 78, 82, 75]):
    ax.text(i, v + 1, str(v), ha='center', fontsize=12)

plt.tight_layout()
plt.savefig('test_method2.png', dpi=150, bbox_inches='tight')
print("✓ 方法2图片已保存: test_method2.png")
plt.close()

print("\n" + "=" * 60)
print("测试方法3: 使用FontProperties并在所有文本中应用")
print("=" * 60)

font_prop = fm.FontProperties(fname='C:/Windows/Fonts/msyh.ttc')

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(['语文', '数学', '英语', '物理'], [85, 78, 82, 75], 
              color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])

ax.set_title('测试中文字体显示 - 方法3', fontproperties=font_prop, fontsize=16, fontweight='bold')
ax.set_xlabel('科目', fontproperties=font_prop, fontsize=12)
ax.set_ylabel('分数', fontproperties=font_prop, fontsize=12)

ax.set_xticks([0, 1, 2, 3])
ax.set_xticklabels(['语文', '数学', '英语', '物理'], fontproperties=font_prop)

for label in ax.get_yticklabels():
    label.set_fontproperties(font_prop)

for i, v in enumerate([85, 78, 82, 75]):
    ax.text(i, v + 1, str(v), ha='center', fontsize=12, fontproperties=font_prop)

plt.tight_layout()
plt.savefig('test_method3.png', dpi=150, bbox_inches='tight')
print("✓ 方法3图片已保存: test_method3.png")
plt.close()

print("\n" + "=" * 60)
print("测试完成，请查看生成的图片")
print("=" * 60)
