import matplotlib.pyplot as plt
import matplotlib
import platform

system = platform.system()
print(f"操作系统: {system}")

available_fonts = [f.name for f in matplotlib.font_manager.fontManager.ttflist]
print(f"可用字体数量: {len(available_fonts)}")

chinese_fonts = [f for f in available_fonts if 'Hei' in f or 'Sun' in f or 'YaHei' in f or 'Song' in f or 'Ming' in f or 'Kai' in f]
print(f"中文字体: {chinese_fonts[:20]}")

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'SimSun', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

fig, ax = plt.subplots(figsize=(10, 6))
ax.bar(['语文', '数学', '英语', '物理'], [85, 78, 82, 75], color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])
ax.set_title('测试中文字体显示', fontsize=16, fontweight='bold')
ax.set_xlabel('科目', fontsize=12)
ax.set_ylabel('分数', fontsize=12)

for i, v in enumerate([85, 78, 82, 75]):
    ax.text(i, v + 1, str(v), ha='center', fontsize=12)

plt.tight_layout()
plt.savefig('test_chinese_font.png', dpi=150, bbox_inches='tight')
print("测试图片已保存: test_chinese_font.png")
plt.show()
