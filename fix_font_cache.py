import matplotlib
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import os
import shutil

print("=" * 60)
print("步骤1: 清除matplotlib字体缓存")
print("=" * 60)

cache_dir = matplotlib.get_cachedir()
print(f"缓存目录: {cache_dir}")

if os.path.exists(cache_dir):
    for item in os.listdir(cache_dir):
        if 'font' in item.lower():
            item_path = os.path.join(cache_dir, item)
            try:
                if os.path.isfile(item_path):
                    os.remove(item_path)
                    print(f"  已删除: {item}")
                elif os.path.isdir(item_path):
                    shutil.rmtree(item_path)
                    print(f"  已删除目录: {item}")
            except Exception as e:
                print(f"  删除失败 {item}: {e}")

print("\n" + "=" * 60)
print("步骤2: 重建字体列表")
print("=" * 60)

fm._load_fontmanager(try_read_cache=False)

font_path = 'C:/Windows/Fonts/msyh.ttc'
print(f"\n检查字体文件: {font_path}")
print(f"文件存在: {os.path.exists(font_path)}")

if os.path.exists(font_path):
    print("\n尝试添加字体到管理器...")
    try:
        fm.fontManager.addfont(font_path)
        print("✓ 字体添加成功")
    except Exception as e:
        print(f"✗ 字体添加失败: {e}")

print("\n" + "=" * 60)
print("步骤3: 查找可用中文字体")
print("=" * 60)

all_fonts = [f.name for f in fm.fontManager.ttflist]
chinese_keywords = ['YaHei', 'Hei', 'Sun', 'Song', 'Kai', 'Ming', 'SimSun', 'SimHei', 'Microsoft']
chinese_fonts = [f for f in all_fonts if any(kw in f for kw in chinese_keywords)]
chinese_fonts = list(set(chinese_fonts))
print(f"找到的中文字体: {chinese_fonts[:20]}")

print("\n" + "=" * 60)
print("步骤4: 测试绘图")
print("=" * 60)

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'SimSun', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

fig, ax = plt.subplots(figsize=(10, 6))
ax.bar(['语文', '数学', '英语', '物理'], [85, 78, 82, 75], 
       color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])
ax.set_title('中文字体测试 - 清除缓存后', fontsize=16, fontweight='bold')
ax.set_xlabel('科目', fontsize=12)
ax.set_ylabel('分数', fontsize=12)

for i, v in enumerate([85, 78, 82, 75]):
    ax.text(i, v + 1, str(v), ha='center', fontsize=12)

plt.tight_layout()
plt.savefig('test_after_cache_clear.png', dpi=150, bbox_inches='tight')
print("✓ 测试图片已保存: test_after_cache_clear.png")
plt.close()

print("\n" + "=" * 60)
print("步骤5: 使用FontProperties直接指定字体文件")
print("=" * 60)

font_prop = fm.FontProperties(fname=font_path)
print(f"字体名称: {font_prop.get_name()}")
print(f"字体文件: {font_prop.get_file()}")

fig, ax = plt.subplots(figsize=(10, 6))
ax.bar(['语文', '数学', '英语', '物理'], [85, 78, 82, 75], 
       color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])

ax.set_title('中文字体测试 - FontProperties', fontproperties=font_prop, fontsize=16, fontweight='bold')
ax.set_xlabel('科目', fontproperties=font_prop, fontsize=12)
ax.set_ylabel('分数', fontproperties=font_prop, fontsize=12)

ax.set_xticks([0, 1, 2, 3])
ax.set_xticklabels(['语文', '数学', '英语', '物理'], fontproperties=font_prop)

for label in ax.get_yticklabels():
    label.set_fontproperties(font_prop)

for i, v in enumerate([85, 78, 82, 75]):
    ax.text(i, v + 1, str(v), ha='center', fontsize=12, fontproperties=font_prop)

plt.tight_layout()
plt.savefig('test_fontproperties.png', dpi=150, bbox_inches='tight')
print("✓ 测试图片已保存: test_fontproperties.png")
plt.close()

print("\n" + "=" * 60)
print("完成！请查看生成的图片")
print("=" * 60)
