# -*- coding: utf-8 -*-
"""
墨尔本房产数据分析
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ── 中文显示设置 ──
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 1. 读取数据
df = pd.read_excel('D:/python/PythonProject1/ii.xlsx')
print(f"数据集：{df.shape[0]} 行 × {df.shape[1]} 列\n")

# 2. 数据概览
print("=" * 50)
print("【1】前5行数据")
print("=" * 50)
print(df.head())
print()

# 3. 缺失值
print("=" * 50)
print("【2】缺失值统计")
print("=" * 50)
missing = df.isnull().sum()
missing_pct = (df.isnull().sum() / len(df) * 100).round(2)
print(pd.DataFrame({'缺失数': missing, '缺失率(%)': missing_pct})[missing > 0])
print()

# 4. 描述性统计
print("=" * 50)
print("【3】描述性统计（数值列）")
print("=" * 50)
print(df.describe().round(2))
print()

# 5. 价格分析
print("=" * 50)
print("【4】价格分析")
print("=" * 50)
print(f"  均价: {df['Price'].mean():,.0f} AUD")
print(f"  中位数: {df['Price'].median():,.0f} AUD")
print(f"  最低: {df['Price'].min():,.0f} AUD")
print(f"  最高: {df['Price'].max():,.0f} AUD")
print()

# 6. 各区域房价
print("=" * 50)
print("【5】区域平均房价")
print("=" * 50)
print(df.groupby('Regionname')['Price'].agg(['mean','median','count']).round(0).rename(
    columns={'mean':'均价','median':'中位价','count':'数量'}))
print()

# ── 可视化 ──
fig, axes = plt.subplots(2, 3, figsize=(16, 10))
fig.suptitle('墨尔本房产数据分析', fontsize=16, fontweight='bold')

# 5.1 房价分布直方图
ax1 = axes[0, 0]
ax1.hist(df['Price'] / 1e6, bins=30, edgecolor='white', color='steelblue')
ax1.set_xlabel('价格 (百万 AUD)')
ax1.set_ylabel('数量')
ax1.set_title('房价分布')

# 5.2 房间数 vs 价格 (箱线图)
ax2 = axes[0, 1]
df.boxplot(column='Price', by='Rooms', ax=ax2, grid=False)
ax2.set_title('房间数与价格关系')
ax2.set_xlabel('房间数')
ax2.set_ylabel('价格')
ax2.figure.suptitle('')

# 5.3 区域平均价格条形图
ax3 = axes[0, 2]
region_price = df.groupby('Regionname')['Price'].mean().sort_values()
colors = plt.cm.RdYlBu_r(np.linspace(0.3, 0.9, len(region_price)))
bars = ax3.barh(region_price.index, region_price.values / 1e6, color=colors)
ax3.set_xlabel('均价 (百万 AUD)')
ax3.set_title('各区域平均房价')

# 5.4 房屋类型分布
ax4 = axes[1, 0]
type_counts = df['Type'].value_counts()
type_labels = {'h':'House (别墅)','u':'Unit (公寓)','t':'Townhouse (联排)'}
type_counts.index = [type_labels.get(i,i) for i in type_counts.index]
ax4.pie(type_counts.values, labels=type_counts.index, autopct='%1.1f%%',
        colors=['lightcoral','lightskyblue','lightgreen'], startangle=90)
ax4.set_title('房屋类型占比')

# 5.5 距离市中心 vs 价格 (散点图)
ax5 = axes[1, 1]
ax5.scatter(df['Distance'], df['Price'] / 1e6, alpha=0.5, s=15, c='steelblue')
z = np.polyfit(df['Distance'], df['Price'] / 1e6, 1)
p = np.poly1d(z)
x_sorted = np.sort(df['Distance'])
ax5.plot(x_sorted, p(x_sorted), 'r--', linewidth=2, label='趋势线')
ax5.set_xlabel('距市中心距离 (km)')
ax5.set_ylabel('价格 (百万 AUD)')
ax5.set_title('距离 vs 价格')
ax5.legend()

# 5.6 建造年份 vs 价格
ax6 = axes[1, 2]
valid = df.dropna(subset=['YearBuilt'])
ax6.scatter(valid['YearBuilt'], valid['Price'] / 1e6, alpha=0.4, s=15, c='teal')
ax6.set_xlabel('建造年份')
ax6.set_ylabel('价格 (百万 AUD)')
ax6.set_title('建造年份 vs 价格')

plt.tight_layout()
plt.savefig('house_analysis.png', dpi=150, bbox_inches='tight')
plt.close()

print("✅ 图表已保存为 house_analysis.png")
print()

# 7. 相关性分析
print("=" * 50)
print("【6】价格相关性分析（Top 10）")
print("=" * 50)
numeric_cols = df.select_dtypes(include=[np.number]).columns
corr = df[numeric_cols].corr()['Price'].drop('Price').sort_values(ascending=False)
print(corr.to_string())
print()

# 8. Top 10 最贵/最便宜郊区
print("=" * 50)
print("【7】最贵的10个郊区")
print("=" * 50)
print(df.groupby('Suburb')['Price'].mean().sort_values(ascending=False).head(10).round(0).to_string())
print()
print("最便宜的10个郊区")
print(df.groupby('Suburb')['Price'].mean().sort_values().head(10).round(0).to_string())
