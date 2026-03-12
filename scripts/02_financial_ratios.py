# scripts/02_financial_ratios.py
import pandas as pd
import os
import numpy as np

def calculate_ratios(df):
    """计算各类财务比率"""
    data = df.copy()
    
    # ====================
    # 盈利能力指标
    # ====================
    data['毛利率'] = (data['营业收入'] - data['营业成本']) / data['营业收入'] * 100
    data['净利率'] = data['净利润'] / data['营业收入'] * 100
    data['ROE'] = data['净利润'] / data['股东权益'] * 100  # 净资产收益率
    data['ROA'] = data['净利润'] / data['总资产'] * 100    # 总资产收益率
    
    # ====================
    # 营运能力指标
    # ====================
    data['总资产周转率'] = data['营业收入'] / data['总资产']
    
    # ====================
    # 偿债能力指标
    # ====================
    data['资产负债率'] = (data['总资产'] - data['股东权益']) / data['总资产'] * 100
    data['权益乘数'] = data['总资产'] / data['股东权益']
    
    # ====================
    # 成长性指标（同比）
    # ====================
    for company in data['公司'].unique():
        mask = data['公司'] == company
        data.loc[mask, '营收增长率'] = data.loc[mask, '营业收入'].pct_change() * 100
        data.loc[mask, '净利润增长率'] = data.loc[mask, '净利润'].pct_change() * 100
    
    return data

if __name__ == '__main__':
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # 读取数据
    df = pd.read_excel(os.path.join(base_dir, 'data', 'financial_data.xlsx'))
    print(f"原始数据加载成功，共{len(df)}条记录")
    
    # 计算指标
    df_ratios = calculate_ratios(df)
    
    # 保存结果
    output_file = os.path.join(base_dir, 'data', 'financial_ratios.xlsx')
    df_ratios.to_excel(output_file, index=False)
    print(f"指标计算完成，已保存至 {output_file}")
    
    # 打印统计摘要
    print("\n=== 关键指标统计 ===")
    print(df_ratios[['毛利率', '净利率', 'ROE', '资产负债率']].describe().round(2))