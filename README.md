# Python CSV Comparator & Analyzer

Simple Python script using pandas to analyze and compare CSV data files.

## Features

- Read and compare multiple CSV files
- Display dataset dimensions (rows/columns)
- Basic data analysis with pandas, numpy, seaborn, scipy

## Prerequisites

- Python 3.7+
- pandas
- numpy
- seaborn
- scipy

## Setup

1. Install dependencies:
```bash
pip install pandas numpy seaborn scipy
```

2. Prepare your CSV files:
   - Place CSV files in the project directory
   - Default expected files: `customers.csv`, `products.csv`, `transactions.csv`
   - Use semicolon (`;`) as separator

## Usage

```bash
python analyze.py
```

The script will:
1. Load CSV files
2. Display dimensions of each dataset
3. Perform basic analysis

## CSV Format

Expected CSV format:
- Separator: `;` (semicolon)
- Encoding: UTF-8
- Headers: First row

Example:
```csv
id;name;email
1;John Doe;john@example.com
2;Jane Smith;jane@example.com
```

## Customization

Modify `analyze.py` to:
- Change CSV file paths
- Add custom analysis functions
- Change separator or encoding
- Add visualization with seaborn

## Security Notes

- CSV files with production data are excluded from git (.gitignore)
- Never commit files containing personal/sensitive data
- Use example datasets for testing

## Troubleshooting

**ImportError: No module named 'pandas'**
```bash
pip install pandas numpy seaborn scipy
```

**FileNotFoundError: 'customers.csv'**
- Ensure CSV files exist in the project directory
- Check file names match the script expectations

**UnicodeDecodeError**
- Verify CSV encoding is UTF-8
- Try adding `encoding='utf-8'` to `pd.read_csv()` calls

## Notes

This is a basic analysis tool created for educational purposes. The code contains intentional typos from the original exercise that should be corrected:
- Line 4: `datatime` -> `datetime`
- Line 7: `set_optino` -> `set_option`
- Lines 9-10: `pdf` -> `pd`

## License

Educational tool for personal use.
