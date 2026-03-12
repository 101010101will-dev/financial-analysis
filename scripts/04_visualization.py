# scripts/04_visualization.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import numpy as np

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

def plot_trends(df, output_dir):
    """绘制各公司指标趋势"""
    companies = df['公司'].unique()
    metrics = ['毛利率', '净利率', 'ROE', '资产负债率']
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    axes = axes.flatten()
    
    for idx, metric in enumerate(metrics):
        ax = axes[idx]
        for company in companies[:5]:  # 只画前5家公司
            company_data = df[df['公司'] == company]
            ax.plot(company_data['年份'], company_data[metric], 
                   marker='o', label=company)
        
        ax.set_title(f'{metric}趋势对比')
        ax.set_xlabel('年份')
        ax.set_ylabel(metric)
        ax.legend()
        ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'trends_comparison.png'), dpi=300)
    plt.show()

def plot_heatmap(df, output_dir):
    """绘制指标相关性热力图"""
    # 选择数值列
    numeric_cols = ['毛利率', '净利率', 'ROE', '资产负债率', 
                    '总资产周转率', '权益乘数']
    corr = df[numeric_cols].corr()
    
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr, annot=True, cmap='RdYlBu', center=0,
                square=True, fmt='.2f')
    plt.title('财务指标相关性热力图')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'correlation_heatmap.png'), dpi=300)
    plt.show()

def plot_dupont_contributions(dupont_df, output_dir):
    """绘制杜邦分析贡献图"""
    # 取最近一年的数据
    latest_year = dupont_df['年份'].max()
    latest = dupont_df[dupont_df['年份'] == latest_year].head(8)
    
    x = np.arange(len(latest))
    width = 0.25
    
    plt.figure(figsize=(14, 6))
    plt.bar(x - width, latest['净利率贡献'], width, label='净利率贡献', color='#2ecc71')
    plt.bar(x, latest['周转率贡献'], width, label='周转率贡献', color='#3498db')
    plt.bar(x + width, latest['杠杆贡献'], width, label='杠杆贡献', color='#e74c3c')
    
    plt.xlabel('公司')
    plt.ylabel('贡献度 (%)')
    plt.title(f'{latest_year}年ROE变化驱动因素分解')
    plt.xticks(x, latest['公司'].tolist(), rotation=45)
    plt.legend()
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'dupont_contributions.png'), dpi=300)
    plt.show()

if __name__ == '__main__':
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_dir = os.path.join(base_dir, 'outputs')
    os.makedirs(output_dir, exist_ok=True)
    
    # 读取数据
    df = pd.read_excel(os.path.join(base_dir, 'data', 'financial_ratios.xlsx'))
    dupont_df = pd.read_excel(os.path.join(output_dir, 'dupont_analysis.xlsx'))
    
    # 生成所有图表
    plot_trends(df, output_dir)
    plot_heatmap(df, output_dir)
    plot_dupont_contributions(dupont_df, output_dir)
    
    print(f"所有图表已保存至 {output_dir}")