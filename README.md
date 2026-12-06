### 📊 Spreadsheet Data Analyzer

A Python automation tool that processes sales spreadsheets (`.csv`), calculates key financial KPIs, and generates an automated executive report.

### 📌 About the Project

Combining my background in **Business Administration** with **Python programming**, this project solves a common corporate challenge: transforming raw spreadsheet data into actionable financial insights (Net Profit, Profit Margin, Top Products, and Sales Performance) without manual formulas.

### 🛠️ Technologies

- **Python 3**
- Built-in `csv` and `collections` modules (zero external dependencies)

### ⚙️ Features

- Calculates **Total Revenue**, **Total Cost**, **Net Profit**, and **Profit Margin (%)**.
- Identifies the **best-selling product** by volume and the **top-performing salesperson** by profit generated.
- Breaks down revenue by product category.
- Automatically exports a formatted `.txt` executive summary.

### 📋 Example Output

```text
==========================================
   RELATÓRIO EXECUTIVO DE VENDAS (KPIs)   
==========================================
Faturamento Total:  R\$ 41,240.00
Custo Total:        R\$ 26,645.00
Lucro Líquido:      R\$ 14,595.00
Margem de Lucro:    35.4%
------------------------------------------
Produto Líder (Qtd): Mouse Sem Fio (15 un.)
Top Vendedor (Lucro): Ana (R\$ 7,470.00)
------------------------------------------
Faturamento por Categoria:
  - Eletronicos: R\$ 29,500.00
  - Acessorios: R\$ 6,940.00
  - Moveis: R\$ 4,800.00
==========================================
```

### 🚀 How to Use

1. Ensure Python 3 is installed.
2. Run the analyzer script:
   ```bash
   python analyzer.py
   ```
3. Check the terminal output or open the generated `relatorio_executivo.txt` file.
