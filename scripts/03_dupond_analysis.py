# scripts/03_dupont_analysis.py
import pandas as pd
import os
import matplotlib.pyplot as plt

def dupont_analysis(df):
    """
    杜邦分析：ROE = 净利率 × 总资产周转率 × 权益乘数
    """
    data = df.copy()
    
    # 杜邦三分拆
    data['净利率'] = data['净利润'] / data['营业收入']
    data['总资产周转率'] = data['营业收入'] / data['总资产']
    data['权益乘数'] = data['总资产'] / data['股东权益']
    data['ROE_dupont'] = data['净利率'] * data['总资产周转率'] * data['权益乘数'] * 100
    
    # 计算各因子对ROE变化的贡献
    results = []
    for company in data['公司'].unique():
        company_data = data[data['公司'] == company].sort_values('年份')
        years = company_data['年份'].tolist()
        
        for i in range(1, len(years)):
            prev = company_data.iloc[i-1]
            curr = company_data.iloc[i]
            
            # 计算各因子变化
            delta_npm = (curr['净利率'] - prev['净利率']) * prev['总资产周转率'] * prev['权益乘数']
            delta_ato = prev['净利率'] * (curr['总资产周转率'] - prev['总资产周转率']) * prev['权益乘数']
            delta_em = prev['净利率'] * prev['总资产周转率'] * (curr['权益乘数'] - prev['权益乘数'])
            
            results.append({
                '公司': company,
                '年份': years[i],
                'ROE变化': curr['ROE_dupont'] - prev['ROE_dupont'],
                '净利率贡献': delta_npm * 100,
                '周转率贡献': delta_ato * 100,
                '杠杆贡献': delta_em * 100
            })
    
    return pd.DataFrame(results), data

if __name__ == '__main__':
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # 读取指标数据
    df = pd.read_excel(os.path.join(base_dir, 'data', 'financial_ratios.xlsx'))
    
    # 杜邦分析
    dupont_df, data_with_dupont = dupont_analysis(df)
    
    # 保存结果
    dupont_df.to_excel(os.path.join(base_dir, 'outputs', 'dupont_analysis.xlsx'), index=False)
    
    print("\n=== 杜邦分析结果（示例）===")
    print(dupont_df.head(10).round(2))
    
    # 找出ROE提升最多的公司
    best_company = dupont_df.groupby('公司')['ROE变化'].mean().idxmax()
    print(f"\nROE平均提升最大的公司: {best_company}")