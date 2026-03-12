# scripts/01_data_prepare.py
import pandas as pd
import os
from datetime import datetime

# ====================
# 创建模拟数据（如果你没有真实数据）
# ====================
def create_sample_data():
    """生成示例财务数据（5家公司，5年数据）"""
    companies = ['公司A', '公司B', '公司C', '公司D', '公司E']
    years = list(range(2019, 2024))
    
    data = []
    for company in companies:
        for year in years:
            # 随机生成合理的财务数据
            revenue = np.random.randint(1000, 10000)  # 营业收入
            cost = revenue * np.random.uniform(0.5, 0.8)  # 营业成本
            profit = revenue - cost - np.random.uniform(50, 200)  # 净利润
            asset = revenue * np.random.uniform(1.5, 3.0)  # 总资产
            equity = asset * np.random.uniform(0.3, 0.7)  # 股东权益
            
            data.append({
                '公司': company,
                '年份': year,
                '营业收入': revenue,
                '营业成本': cost,
                '净利润': profit,
                '总资产': asset,
                '股东权益': equity
            })
    
    df = pd.DataFrame(data)
    return df

# ====================
# 主程序
# ====================
if __name__ == '__main__':
    # 获取项目根目录
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, 'data')
    os.makedirs(data_dir, exist_ok=True)
    
    # 尝试读取真实数据，如果没有则创建模拟数据
    try:
        df = pd.read_excel(os.path.join(data_dir, 'financial_data.xlsx'))
        print("成功读取真实数据")
    except:
        print("未找到真实数据，生成模拟数据...")
        import numpy as np
        df = create_sample_data()
        df.to_excel(os.path.join(data_dir, 'financial_data.xlsx'), index=False)
        print("模拟数据已保存")
    
    print(f"数据形状: {df.shape}")
    print(f"数据列: {df.columns.tolist()}")
    print(f"数据范围: {df['年份'].min()} - {df['年份'].max()}")
    print(f"公司数量: {df['公司'].nunique()}")