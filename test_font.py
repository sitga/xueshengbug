import matplotlib.pyplot as plt
import matplotlib
import platform
import os

print("="*60)
print("Matplotlib 字体配置测试")
print("="*60)

print(f"\n操作系统: {platform.system()}")
print(f"Matplotlib版本: {matplotlib.__version__}")

# 检查可用的中文字体
print("\n系统中可用的中文字体:")
chinese_fonts = ['Microsoft YaHei', 'SimHei', 'SimSun', 'NSimSun']
available_fonts = [f.name for f in matplotlib.font_manager.fontManager.ttflist]

for font in chinese_fonts:
    status = "✓ 可用" if font in available_fonts else "✗ 未找到"
    print(f"  {font}: {status}")

# 当前字体设置
print("\n当前字体配置:")
print(f"  font.family: {plt.rcParams['font.family']}")
print(f"  font.sans-serif: {plt.rcParams['font.sans-serif'][:5]}")
print(f"  axes.unicode_minus: {plt.rcParams['axes.unicode_minus']}")

# 测试绘图
print("\n生成测试图片...")
plt.figure(figsize=(8, 4))
plt.plot([1, 2, 3], [4, 5, 6])
plt.title('中文标题测试 - Test Chinese Title')
plt.xlabel('X轴标签')
plt.ylabel('Y轴标签')
plt.text(2, 5, '测试中文字体显示', fontsize=12)
plt.savefig('font_test.png', dpi=150, bbox_inches='tight')
print("✓ 测试图片已保存: font_test.png")
plt.close()

print("\n请查看 font_test.png 文件是否存在中文乱码")
