# Dataset Cleaner

A Python script that automatically cleans messy CSV files by removing duplicates, handling missing values, normalizing numeric data, and standardizing column names.

## Features

- **Duplicate Removal**: Automatically removes duplicate rows
- **Smart Missing Value Handling**:
  - Drops rows where more than 50% of values are null
  - Fills numeric column nulls with the column mean
  - Fills categorical column nulls with the mode
- **Data Normalization**: Applies min-max normalization to all numeric columns
- **Column Name Cleaning**: Strips whitespace and converts to snake_case
- **Value Cleaning**: Strips whitespace from all string values
- **Summary Report**: Prints a detailed summary of cleaning operations

## Requirements

- Python 3.6+
- pandas

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/DatasetCleaner.git
cd DatasetCleaner
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the script with a CSV file as an argument:

```bash
python dataset_cleaner.py <path_to_csv_file>
```

### Example

```bash
python dataset_cleaner.py data.csv
```

This will create a cleaned version named `data_cleaned.csv` in the same directory.

## Output

The script generates:
- A cleaned CSV file: `<original_name>_cleaned.csv`
- A summary report showing:
  - Original row count
  - Cleaned row count
  - Number of columns normalized

## How It Works

1. **Load CSV**: Reads the input CSV file using pandas
2. **Clean Column Names**: Strips whitespace and converts to snake_case
3. **Clean Values**: Strips whitespace from all string values
4. **Remove Duplicates**: Eliminates duplicate rows
5. **Handle Missing Values**:
   - Drops rows with >50% null values
   - Fills remaining nulls in numeric columns with mean
   - Fills remaining nulls in categorical columns with mode
6. **Normalize Numeric Columns**: Applies min-max normalization (0-1 scale)
7. **Save Results**: Writes cleaned data to new CSV file

## Example Output

```
Loading CSV file: data.csv
Original row count: 1000
Original column count: 10

Step 1: Cleaning column names...
Step 2: Converting column names to snake_case...
Step 3: Stripping whitespace from values...
Step 4: Removing duplicate rows...
  Removed 5 duplicate row(s)

Step 5: Handling missing values...
  Dropped 2 row(s) with >50% null values
  Found 5 numeric column(s)
  Found 5 categorical column(s)
  Filled 10 null value(s) in 'age' with mean: 35.50
  Filled 3 null value(s) in 'city' with mode: 'New York'

Step 6: Normalizing numeric columns...
  Normalized 'age' (range: 18.00 to 65.00)
  Normalized 'salary' (range: 30000.00 to 100000.00)

==================================================
CLEANING SUMMARY
==================================================
Original row count:        1000
Cleaned row count:         993
Rows removed:              7
Number of columns normalized: 5
Output file:               data_cleaned.csv
==================================================
```

## License

MIT License - see LICENSE file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Issues

If you encounter any issues or have suggestions, please open an issue on GitHub.

