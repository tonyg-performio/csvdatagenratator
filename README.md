# Enhanced CSV Data Generator

A powerful Python utility for generating large, customizable CSV datasets from existing Excel/CSV templates. Perfect for performance testing, data analysis, and creating realistic test datasets.

## 🚀 Features

- **Multi-format Input**: Reads both CSV and Excel (.xlsx) files as templates
- **Smart Pattern Generation**: Generates incremental IDs, randomized data, and date ranges
- **Flexible Data Control**: Keep existing data or start fresh with new records
- **Product List Integration**: Load product catalogs from external files
- **Large Dataset Support**: Efficiently generate thousands or millions of records
- **Data Preservation**: Automatic backup creation before modifications
- **CSV Output**: Always outputs clean CSV files regardless of input format

## 📋 Prerequisites

- Python 3.7+
- Virtual environment (recommended)
- Required packages: `pandas`, `openpyxl`

## 🛠️ Installation

1. **Clone or download** the script to your working directory
2. **Set up virtual environment** (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
3. **Install dependencies**:
   ```bash
   pip install pandas openpyxl
   ```

## 🎯 Quick Start

1. **Prepare your template file** (CSV or Excel) with desired column headers
2. **Run the generator**:
   ```bash
   python enhanced_csv_generator_refactored.py
   ```
3. **Follow the interactive prompts** to configure your data generation

## 📖 Usage Guide

### Step 1: File Input
- Provide the path to your CSV or Excel template file
- The script reads headers and existing data automatically
- Supports both relative and absolute file paths

### Step 2: Data Handling Options
When existing data is found, choose:
- **Option 1**: Keep existing records and append new data
- **Option 2**: Remove existing records and only keep new data

### Step 3: Configure Data Patterns

#### Unique ID Generation
- **Custom Pattern**: Enter base pattern like `UUID1`, `USER1`, `ID1`
- **Auto-generation**: Leave blank for default `ID000001`, `ID000002`, etc.
- **Result**: Creates incremental sequences (UUID1, UUID2, UUID3...)

#### Team Configuration
- **Manual Entry**: Comma-separated team names (`TeamA,TeamB,TeamC`)
- **Default Teams**: Uses built-in team list
- **Random Assignment**: Teams are randomly assigned to records

#### Product ID Management
- **Single Product**: Same product ID for all records
- **Product File**: Load from external file (CSV or TXT format)
- **Random Selection**: Products randomly assigned from loaded list

#### Date Generation
- **Month Selection**: Specify month (name, abbreviation, or number)
- **Year Selection**: Default current year or custom year
- **Random Dates**: Generates random dates within the specified month

### Step 4: Record Generation
- Specify the number of records to generate
- Monitor progress with real-time updates
- Review sample output upon completion

## 📊 Supported Data Types

| Column Type | Pattern Options | Example Output |
|-------------|----------------|----------------|
| Unique ID | Custom base pattern | UUID1, UUID2, UUID3 |
| Period | Fixed number | 1, 2024, Q1 |
| Participant EID | Incremental pattern | participant1, user001 |
| Team | Manual list or defaults | TeamA, Development, QA |
| Event Date | Month/year range | 15/01/2025, 23/03/2024 |
| Customer Name | Incremental pattern | customer1, client001 |
| Product ID | File-based or single | ABC-123, PROD-456 |
| Value | Random decimals | 125.67, 899.23 |

## 🗂️ File Organization

```
your-project/
├── enhanced_csv_generator_refactored.py  # Main script
├── template.xlsx                         # Your input template
├── product_list.csv                      # Product catalog (optional)
├── output_generated.csv                  # Generated dataset
└── template_backup.xlsx                  # Automatic backup
```

## 💡 Best Practices

### For Large Datasets (10K+ records)
- Start with smaller batches to test patterns
- Use product files for realistic variety
- Monitor memory usage for extremely large datasets
- Consider splitting very large outputs into multiple files

### For Performance Testing
- Use incremental patterns for predictable data
- Include realistic date ranges for time-based testing
- Vary team assignments for load distribution
- Use meaningful product catalogs for authentic scenarios

### For Data Analysis
- Maintain consistent patterns for trend analysis
- Use realistic value ranges for accurate modeling
- Include proper date distributions
- Document your generation parameters

## 🔧 Advanced Configuration

### Product List Files
Create product lists in two formats:

**CSV Format** (`products.csv`):
```csv
Product ID
ABC-1234
DEF-5678
GHI-9012
```

**Text Format** (`products.txt`):
```
ABC-1234
DEF-5678
GHI-9012
```

### Custom Templates
Your template file should include columns with descriptive names:
- `Unique ID (optional, text)`
- `Period (optional, number)`
- `Team (optional, text)`
- `Event Date (optional, date)`
- etc.

## 🚨 Troubleshooting

### Common Issues

**"pandas not available"**
- Install pandas: `pip install pandas openpyxl`
- Verify virtual environment activation

**"File not found"**
- Use absolute file paths
- Ensure file exists in specified location
- Check file permissions

**"Memory error with large datasets"**
- Generate data in smaller batches
- Close other applications
- Consider available system memory

**"Product file not loading"**
- Verify file format (CSV or TXT)
- Check for empty lines or formatting issues
- Ensure file is in the working directory

## 📈 Performance Guidelines

| Dataset Size | Recommended RAM | Estimated Time |
|--------------|-----------------|----------------|
| 1K records | 512MB+ | < 1 second |
| 10K records | 1GB+ | < 5 seconds |
| 100K records | 2GB+ | < 30 seconds |
| 1M records | 4GB+ | < 5 minutes |
| 10M records | 8GB+ | < 30 minutes |

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Test with various dataset sizes
4. Submit a pull request with clear documentation

## 📝 License

This utility is provided as-is for internal engineering use. Modify and distribute according to your organization's guidelines.

## 🆘 Support

For issues or enhancements:
1. Check this README for troubleshooting tips
2. Review your template file format
3. Test with smaller datasets first
4. Document your specific use case and error messages

---

**Happy Dataset Generation!** 🎉

*Use this tool responsibly and always backup your original data files.*
