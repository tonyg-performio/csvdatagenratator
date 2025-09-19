#!/usr/bin/env python3
"""
Enhanced CSV Data Generator - Refactored Version
- Reads CSV and XLSX files for headers
- Generates CSV files only
- User input for Unique ID, Team, and Product patterns
- Support for product list from external file
- Interactive data pattern input
"""

import csv
import random
import string
from datetime import datetime, timedelta
import os
import calendar
import re

# Try to import pandas for XLSX support
try:
    import pandas as pd
    PANDAS_AVAILABLE = True
    print("✅ pandas available - XLSX input files supported")
except ImportError:
    PANDAS_AVAILABLE = False
    print("⚠️  pandas not available - Only CSV input files supported")
    print("   Install with: pip install pandas openpyxl")

def read_file_headers(file_path):
    """Read headers from CSV or XLSX file"""
    
    file_ext = os.path.splitext(file_path)[1].lower()
    
    if file_ext == '.xlsx':
        if not PANDAS_AVAILABLE:
            print("❌ Cannot read XLSX files without pandas. Please install pandas and openpyxl.")
            return None
        
        try:
            # Read XLSX file
            df = pd.read_excel(file_path)
            headers = df.columns.tolist()
            existing_data = df.values.tolist()
            print(f"✅ Successfully read XLSX file: {len(headers)} columns, {len(existing_data)} rows")
            return headers, existing_data
        except Exception as e:
            print(f"❌ Error reading XLSX file: {e}")
            return None
    
    elif file_ext == '.csv':
        try:
            # Read CSV file
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                headers = next(reader)
                existing_data = list(reader)
            print(f"✅ Successfully read CSV file: {len(headers)} columns, {len(existing_data)} rows")
            return headers, existing_data
        except Exception as e:
            print(f"❌ Error reading CSV file: {e}")
            return None
    
    else:
        print(f"❌ Unsupported file type: {file_ext}. Supported: .csv, .xlsx")
        return None

def read_product_list_from_file(file_path):
    """Read product list from a file in the directory"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            # Try CSV format first
            if file_path.endswith('.csv'):
                reader = csv.reader(f)
                products = []
                for row in reader:
                    if row:  # Skip empty rows
                        products.append(row[0])  # Take first column
            else:
                # Plain text file - one product per line
                products = [line.strip() for line in f if line.strip()]
        
        print(f"✅ Loaded {len(products)} products from {file_path}")
        return products
    except Exception as e:
        print(f"❌ Error reading product file: {e}")
        return []

def list_files_in_directory(directory="."):
    """List files in the current directory"""
    try:
        files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
        return files
    except Exception as e:
        print(f"❌ Error listing files: {e}")
        return []

def get_month_dates(month_input, year=None):
    """Generate dates for a given month in DD/MM/YYYY format"""
    if year is None:
        year = datetime.now().year
    
    # Parse month input (could be number, name, or abbreviation)
    month_map = {
        'january': 1, 'jan': 1, 'february': 2, 'feb': 2, 'march': 3, 'mar': 3,
        'april': 4, 'apr': 4, 'may': 5, 'june': 6, 'jun': 6,
        'july': 7, 'jul': 7, 'august': 8, 'aug': 8, 'september': 9, 'sep': 9,
        'october': 10, 'oct': 10, 'november': 11, 'nov': 11, 'december': 12, 'dec': 12
    }
    
    if month_input.isdigit():
        month = int(month_input)
    else:
        month = month_map.get(month_input.lower())
    
    if not month or month < 1 or month > 12:
        print(f"❌ Invalid month: {month_input}")
        return []
    
    # Get number of days in the month
    _, days_in_month = calendar.monthrange(year, month)
    
    # Generate all dates for the month
    dates = []
    for day in range(1, days_in_month + 1):
        date_str = f"{day:02d}/{month:02d}/{year}"
        dates.append(date_str)
    
    return dates

def generate_incremental_pattern(base_pattern, count):
    """Generate incremental patterns like part1, part2, part3..."""
    match = re.search(r'(\D+)(\d*)', base_pattern)
    if match:
        base_text = match.group(1)
        start_num = int(match.group(2)) if match.group(2) else 1
    else:
        base_text = base_pattern
        start_num = 1
    
    patterns = []
    for i in range(count):
        patterns.append(f"{base_text}{start_num + i}")
    
    return patterns

def generate_data_for_header(header, pattern_info, record_index, total_records):
    """Generate data for a specific header based on pattern"""
    header_lower = header.lower()
    
    # Unique ID - user input pattern
    if 'unique' in header_lower and 'id' in header_lower:
        if 'unique_id_patterns' in pattern_info:
            return pattern_info['unique_id_patterns'][record_index % len(pattern_info['unique_id_patterns'])]
        else:
            return f"ID{record_index + 1:06d}"
    
    # Event Date - DD/MM/YYYY format from specified month
    elif 'event' in header_lower and 'date' in header_lower:
        if 'dates' in pattern_info:
            return random.choice(pattern_info['dates'])
        else:
            current_month = datetime.now().month
            current_year = datetime.now().year
            day = random.randint(1, 28)
            return f"{day:02d}/{current_month:02d}/{current_year}"
    
    # Participant EID - incremental pattern
    elif 'participant' in header_lower and 'eid' in header_lower:
        if 'participant_patterns' in pattern_info:
            return pattern_info['participant_patterns'][record_index % len(pattern_info['participant_patterns'])]
        else:
            return f"part{record_index + 1}"
    
    # Team - user input or randomized from list
    elif 'team' in header_lower:
        if 'team_patterns' in pattern_info:
            return random.choice(pattern_info['team_patterns'])
        else:
            return f"Team{record_index + 1}"
    
    # Customer Name - incremental pattern
    elif 'customer' in header_lower and 'name' in header_lower:
        if 'customer_patterns' in pattern_info:
            return pattern_info['customer_patterns'][record_index % len(pattern_info['customer_patterns'])]
        else:
            return f"customer{record_index + 1}"
    
    # Product ID - user input or randomized from file
    elif 'product' in header_lower and 'id' in header_lower:
        if 'product_list' in pattern_info:
            return random.choice(pattern_info['product_list'])
        elif 'product_pattern' in pattern_info:
            return pattern_info['product_pattern']
        else:
            return "prod1"
    
    # Period - user input number for all records
    elif 'period' in header_lower:
        if 'period_value' in pattern_info:
            return pattern_info['period_value']
        else:
            return "1"
    
    # Value - random decimal between 100 and 1000
    elif 'value' in header_lower:
        return f"{random.uniform(100, 1000):.2f}"
    
    # Default data generation for other headers
    elif 'id' in header_lower and 'unique' not in header_lower:
        return f"ID{record_index + 1:06d}"
    elif 'name' in header_lower and 'customer' not in header_lower:
        names = ['John', 'Jane', 'Mike', 'Sarah', 'David', 'Lisa', 'Tom', 'Anna']
        return random.choice(names)
    elif 'email' in header_lower:
        domains = ['gmail.com', 'yahoo.com', 'company.com', 'test.com']
        name = ''.join(random.choices(string.ascii_lowercase, k=8))
        return f"{name}@{random.choice(domains)}"
    elif 'phone' in header_lower:
        return f"+1{random.randint(1000000000, 9999999999)}"
    elif 'age' in header_lower:
        return str(random.randint(18, 80))
    elif 'amount' in header_lower or 'price' in header_lower or 'cost' in header_lower:
        return f"{random.uniform(10, 1000):.2f}"
    elif 'date' in header_lower and 'event' not in header_lower:
        start_date = datetime(datetime.now().year, 1, 1)
        end_date = datetime(datetime.now().year, 12, 31)
        random_date = start_date + timedelta(days=random.randint(0, (end_date - start_date).days))
        return random_date.strftime("%d/%m/%Y")
    elif 'status' in header_lower:
        statuses = ['Active', 'Inactive', 'Pending', 'Completed', 'In Progress']
        return random.choice(statuses)
    else:
        return f"Data{record_index + 1}"

def get_user_patterns(headers):
    """Get user input for data patterns"""
    print(f"\n📋 Configure Data Patterns")
    print("=" * 50)
    
    pattern_info = {}
    
    for i, header in enumerate(headers, 1):
        header_lower = header.lower()
        print(f"\n{i}. Header: '{header}'")
        
        # Unique ID pattern
        if 'unique' in header_lower and 'id' in header_lower:
            base_pattern = input(f"   🆔 Enter base pattern for Unique ID (e.g., 'ID1', 'USER1'): ").strip()
            if base_pattern:
                pattern_info['unique_id_base'] = base_pattern
                print(f"   ✅ Will generate incremental pattern starting with '{base_pattern}'")
            else:
                print(f"   🔄 Will auto-generate IDs like ID000001, ID000002, etc.")
        
        # Event Date pattern
        elif 'event' in header_lower and 'date' in header_lower:
            month_input = input(f"   📅 Enter month for Event Date (e.g., 'January', 'Jan', '1'): ").strip()
            if month_input:
                year_input = input(f"   📅 Enter year (default: {datetime.now().year}): ").strip()
                year = int(year_input) if year_input.isdigit() else datetime.now().year
                dates = get_month_dates(month_input, year)
                if dates:
                    pattern_info['dates'] = dates
                    print(f"   ✅ Will generate dates from {dates[0]} to {dates[-1]}")
                else:
                    print(f"   ❌ Invalid month, using random dates")
        
        # Participant EID pattern
        elif 'participant' in header_lower and 'eid' in header_lower:
            base_pattern = input(f"   🔢 Enter base pattern for Participant EID (e.g., 'part1'): ").strip()
            if base_pattern:
                pattern_info['participant_base'] = base_pattern
                print(f"   ✅ Will generate incremental pattern starting with '{base_pattern}'")
        
        # Team pattern
        elif 'team' in header_lower:
            print(f"   👥 Team configuration options:")
            print(f"       1. Enter team names manually (comma-separated)")
            print(f"       2. Use default teams")
            choice = input(f"   Choose option (1 or 2): ").strip()
            
            if choice == '1':
                teams_input = input(f"   👥 Enter team names (comma-separated, e.g., 'TeamA,TeamB,TeamC'): ").strip()
                if teams_input:
                    teams = [team.strip() for team in teams_input.split(',') if team.strip()]
                    pattern_info['team_patterns'] = teams
                    print(f"   ✅ Will randomly assign from teams: {teams}")
                else:
                    pattern_info['team_patterns'] = ['TeamA', 'TeamB', 'TeamC', 'TeamD']
                    print(f"   🔄 Using default teams: TeamA, TeamB, TeamC, TeamD")
            else:
                pattern_info['team_patterns'] = ['TeamA', 'TeamB', 'TeamC', 'TeamD']
                print(f"   🔄 Using default teams: TeamA, TeamB, TeamC, TeamD")
        
        # Customer Name pattern  
        elif 'customer' in header_lower and 'name' in header_lower:
            base_pattern = input(f"   👤 Enter base pattern for Customer Name (e.g., 'customer1'): ").strip()
            if base_pattern:
                pattern_info['customer_base'] = base_pattern
                print(f"   ✅ Will generate incremental pattern starting with '{base_pattern}'")
        
        # Product ID pattern
        elif 'product' in header_lower and 'id' in header_lower:
            print(f"   📦 Product configuration options:")
            print(f"       1. Enter a single product ID for all records")
            print(f"       2. Load product list from a file in directory")
            choice = input(f"   Choose option (1 or 2): ").strip()
            
            if choice == '2':
                # Show available files
                files = list_files_in_directory()
                print(f"   📁 Available files in directory:")
                for idx, file in enumerate(files, 1):
                    print(f"       {idx}. {file}")
                
                file_input = input(f"   📄 Enter filename for product list: ").strip()
                if file_input and file_input in files:
                    products = read_product_list_from_file(file_input)
                    if products:
                        pattern_info['product_list'] = products
                        print(f"   ✅ Will randomly select from {len(products)} products")
                    else:
                        product_pattern = input(f"   📦 File read failed. Enter single Product ID: ").strip() or "prod1"
                        pattern_info['product_pattern'] = product_pattern
                        print(f"   ✅ Will use '{product_pattern}' for all records")
                else:
                    product_pattern = input(f"   📦 File not found. Enter single Product ID: ").strip() or "prod1"
                    pattern_info['product_pattern'] = product_pattern
                    print(f"   ✅ Will use '{product_pattern}' for all records")
            else:
                product_pattern = input(f"   📦 Enter Product ID (same for all records, e.g., 'prod1'): ").strip()
                if product_pattern:
                    pattern_info['product_pattern'] = product_pattern
                    print(f"   ✅ Will use '{product_pattern}' for all records")
        
        # Period - user input number
        elif 'period' in header_lower:
            period_value = input(f"   🔢 Enter Period number (same for all records, e.g., '1', '2024'): ").strip()
            if period_value:
                pattern_info['period_value'] = period_value
                print(f"   ✅ Will use '{period_value}' for all records")
        
        # Value - automatic random decimals between 100-1000
        elif 'value' in header_lower:
            print(f"   🎲 Will generate random decimal values between 100.00 and 1000.00")
        
        else:
            print(f"   🔄 Will auto-generate realistic data for '{header}'")
    
    return pattern_info

def generate_csv_data():
    """Main function to generate CSV data"""
    print("🚀 Enhanced CSV Data Generator (Reads XLSX/CSV, Outputs CSV)")
    print("=" * 60)
    
    # Get file path
    file_path = input("📁 Enter the path to your CSV/XLSX file: ").strip()
    
    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        return
    
    # Read headers and existing data
    file_info = read_file_headers(file_path)
    if not file_info:
        return
    
    headers, existing_data = file_info
    
    # Display headers
    print(f"\n📋 Found {len(headers)} headers:")
    for i, header in enumerate(headers, 1):
        print(f"   {i}. {header}")
    
    print(f"\n📊 Current file has {len(existing_data)} existing records")
    
    # Ask user about existing data handling
    keep_existing = True
    if len(existing_data) > 0:
        print(f"\n🗂️  Existing Data Options:")
        print(f"   1. Keep existing {len(existing_data)} records and append new data")
        print(f"   2. Remove existing records and only keep new data")
        while True:
            choice = input(f"   Choose option (1 or 2): ").strip()
            if choice == "1":
                keep_existing = True
                print(f"   ✅ Will keep existing {len(existing_data)} records and append new data")
                break
            elif choice == "2":
                keep_existing = False
                print(f"   ✅ Will remove existing {len(existing_data)} records and only keep new data")
                break
            else:
                print("   ❌ Please enter 1 or 2")
    
    # Get user patterns
    pattern_info = get_user_patterns(headers)
    
    # Get number of records to add
    while True:
        try:
            num_records = int(input(f"\n🔢 How many records do you want to add? "))
            if num_records > 0:
                break
            else:
                print("❌ Please enter a positive number")
        except ValueError:
            print("❌ Please enter a valid number")
    
    # Generate incremental patterns if needed
    if 'unique_id_base' in pattern_info:
        pattern_info['unique_id_patterns'] = generate_incremental_pattern(
            pattern_info['unique_id_base'], num_records
        )
    
    if 'participant_base' in pattern_info:
        pattern_info['participant_patterns'] = generate_incremental_pattern(
            pattern_info['participant_base'], num_records
        )
    
    if 'customer_base' in pattern_info:
        pattern_info['customer_patterns'] = generate_incremental_pattern(
            pattern_info['customer_base'], num_records
        )
    
    # Generate new data
    print(f"\n🔄 Generating {num_records} records...")
    
    new_data = []
    for record_index in range(num_records):
        record = []
        for header in headers:
            value = generate_data_for_header(header, pattern_info, record_index, num_records)
            record.append(value)
        new_data.append(record)
        
        # Show progress for large datasets
        if (record_index + 1) % 1000 == 0:
            print(f"   Generated {record_index + 1} records...")
    
    # Combine existing and new data based on user choice
    if keep_existing:
        all_data = existing_data + new_data
        total_records = len(existing_data) + len(new_data)
        action_msg = f"added {len(new_data)}"
    else:
        all_data = new_data
        total_records = len(new_data)
        action_msg = f"replaced with {len(new_data)} new"
    
    # Save the data (always as CSV)
    output_path = f"{os.path.splitext(file_path)[0]}_generated.csv"
    backup_path = f"{os.path.splitext(file_path)[0]}_backup{os.path.splitext(file_path)[1]}"
    
    # Create backup of original file
    if file_path.lower().endswith('.csv'):
        with open(file_path, 'r', encoding='utf-8') as src, open(backup_path, 'w', encoding='utf-8', newline='') as dst:
            dst.write(src.read())
    elif file_path.lower().endswith('.xlsx') and PANDAS_AVAILABLE:
        # Backup original XLSX
        df_backup = pd.read_excel(file_path)
        df_backup.to_excel(backup_path, index=False)
    
    # Write new CSV file with all data
    with open(output_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(all_data)
    
    print(f"\n✅ Success!")
    print(f"   📁 Updated file: {output_path}")
    print(f"   💾 Backup created: {backup_path}")
    print(f"   📊 Total records: {total_records} ({action_msg})")
    
    # Show sample of generated data
    print(f"\n📋 Sample of generated data:")
    print("   " + " | ".join(headers))
    print("   " + "-" * (len(" | ".join(headers))))
    for i, record in enumerate(new_data[:3]):
        print("   " + " | ".join(str(val) for val in record))
    if len(new_data) > 3:
        print(f"   ... and {len(new_data) - 3} more records")

if __name__ == "__main__":
    try:
        generate_csv_data()
    except KeyboardInterrupt:
        print(f"\n\n⏹️  Operation cancelled by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
