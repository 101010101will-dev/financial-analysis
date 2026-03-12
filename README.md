# 上市公司财务分析与杜邦分析项目

## 项目简介
本项目利用上市公司财务报表数据，通过Python进行自动化财务分析，计算盈利能力、偿债能力、营运能力等核心指标，并基于杜邦分析法拆解ROE驱动因素。项目完整覆盖数据清洗、指标计算、可视化分析及结论输出全流程，可作为财务分析/财务BP岗位的实践作品。

## 数据来源
- 方案一：使用模拟数据（项目自带，可直接运行）
- 方案二：Kaggle公开数据集 "Financial Statements of US Companies"
- 方案三：原点参数全球经济金融数据库（校园网试用）

## 项目结构
financial_analysis/
├── data/ # 存放原始数据
├── scripts/ # Python脚本
│ ├── 01_data_prepare.py # 数据准备
│ ├── 02_financial_ratios.py # 指标计算
│ ├── 03_dupont_analysis.py # 杜邦分析
│ ├── 04_visualization.py # 可视化
│ └── 05_summary_report.py # 结论报告
├── outputs/ # 输出图表和结果
├── README.md
└── requirements.txt


## 运行步骤
1. 创建虚拟环境
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows

## 安装依赖
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

## 按顺序运行脚本
python scripts/01_data_prepare.py
python scripts/02_financial_ratios.py
python scripts/03_dupont_analysis.py
python scripts/04_visualization.py
python scripts/05_summary_report.py

## 查看结果
财务指标：data/financial_ratios.xlsx
杜邦分析：outputs/dupont_analysis.xlsx
可视化图表：outputs/ 下的PNG图片
分析报告：outputs/analysis_summary.txt

# 主要分析结论
【盈利能力分析（2023年）】
 平均ROE: 30.96%
 平均毛利率: 36.85%
 平均净利率: 35.09%

 ROE最高的公司: 公司E (52.02%)

【偿债能力分析】
 平均资产负债率: 47.62%

【杜邦分析结论】
 2023年ROE变化驱动因素:
   净利率贡献: -5.80%
   资产周转率贡献: -6.56%
   财务杠杆贡献: -6.30%
 主要驱动因素: 周转率贡献

【趋势判断】
 ROE呈下降趋势，需关注盈利能力

【运营建议】
1. 重点关注公司E的成功经验，分析其高ROE的驱动因素

# 作者
ZC