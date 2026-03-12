# scripts/05_summary_report.py
import pandas as pd
import os

def generate_summary(df, dupont_df):
    """生成分析结论"""
    summary = []
    
    # 1. 整体概况
    summary.append("="*50)
    summary.append("财务分析项目核心结论")
    summary.append("="*50)
    
    # 2. 盈利能力
    latest_year = df['年份'].max()
    latest = df[df['年份'] == latest_year]
    
    avg_roe = latest['ROE'].mean()
    avg_gpm = latest['毛利率'].mean()
    avg_npm = latest['净利率'].mean()
    
    summary.append(f"\n【盈利能力分析（{latest_year}年）】")
    summary.append(f"- 平均ROE: {avg_roe:.2f}%")
    summary.append(f"- 平均毛利率: {avg_gpm:.2f}%")
    summary.append(f"- 平均净利率: {avg_npm:.2f}%")
    
    # 找出最佳公司
    best_roe = latest.loc[latest['ROE'].idxmax()]
    summary.append(f"\n- ROE最高的公司: {best_roe['公司']} ({best_roe['ROE']:.2f}%)")
    
    # 3. 偿债能力
    avg_debt = latest['资产负债率'].mean()
    summary.append(f"\n【偿债能力分析】")
    summary.append(f"- 平均资产负债率: {avg_debt:.2f}%")
    
    high_debt = latest[latest['资产负债率'] > 70]
    if len(high_debt) > 0:
        summary.append(f"- 高负债风险公司({len(high_debt)}家): {', '.join(high_debt['公司'].tolist())}")
    
    # 4. 杜邦分析
    summary.append(f"\n【杜邦分析结论】")
    
    # 计算各因子平均贡献
    avg_contrib = dupont_df.groupby('年份')[['净利率贡献', '周转率贡献', '杠杆贡献']].mean()
    latest_contrib = avg_contrib.loc[latest_year]
    
    summary.append(f"- {latest_year}年ROE变化驱动因素:")
    summary.append(f"  * 净利率贡献: {latest_contrib['净利率贡献']:.2f}%")
    summary.append(f"  * 资产周转率贡献: {latest_contrib['周转率贡献']:.2f}%")
    summary.append(f"  * 财务杠杆贡献: {latest_contrib['杠杆贡献']:.2f}%")
    
    # 找出主要驱动因素
    max_factor = latest_contrib.abs().idxmax()
    summary.append(f"- 主要驱动因素: {max_factor}")
    
    # 5. 趋势分析
    trend = df.groupby('年份')[['ROE', '毛利率', '净利率']].mean()
    roe_trend = trend['ROE'].pct_change() * 100
    
    if roe_trend.iloc[-1] > 0:
        summary.append(f"\n【趋势判断】")
        summary.append(f"- ROE呈上升趋势，最近一年增长 {roe_trend.iloc[-1]:.1f}%")
    else:
        summary.append(f"\n【趋势判断】")
        summary.append(f"- ROE呈下降趋势，需关注盈利能力")
    
    # 6. 运营建议
    summary.append(f"\n【运营建议】")
    summary.append(f"1. 重点关注{best_roe['公司']}的成功经验，分析其高ROE的驱动因素")
    
    if avg_npm < 15:
        summary.append(f"2. 行业净利率偏低({avg_npm:.1f}%)，建议优化成本结构或提高产品附加值")
    
    if avg_debt > 60:
        summary.append(f"3. 整体负债水平较高({avg_debt:.1f}%)，建议控制财务风险")
    
    summary.append(f"\n" + "="*50)
    
    return "\n".join(summary)

if __name__ == '__main__':
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # 读取数据
    df = pd.read_excel(os.path.join(base_dir, 'data', 'financial_ratios.xlsx'))
    dupont_df = pd.read_excel(os.path.join(base_dir, 'outputs', 'dupont_analysis.xlsx'))
    
    # 生成报告
    report = generate_summary(df, dupont_df)
    
    # 保存报告
    with open(os.path.join(base_dir, 'outputs', 'analysis_summary.txt'), 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(report)