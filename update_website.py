import json
import os
import re

# Paths
INPUT_FILES = [
    'eval_output_utf8.txt',
    'eval_output.txt'
]
OUTPUT_FILE = os.path.join('website', 'data.json')

def parse_eval_output():
    results = []
    
    # Try reading available txt files
    content = ""
    for file in INPUT_FILES:
        try:
            if os.path.exists(file):
                with open(file, 'r', encoding='utf-8') as f:
                    content = f.read()
                break # Found and read successfully
        except UnicodeDecodeError:
            try:
                # Fallback to utf-16 if utf-8 fails
                with open(file, 'r', encoding='utf-16') as f:
                    content = f.read()
                break
            except Exception:
                pass

    if not content:
        print("No evaluation output files found to parse. Defaulting to empty.")
        return results

    # Regex logic to extract data block by block
    # A block starts with "Domain: ... | Dataset: ... | Task: ..."
    blocks = re.split(r'Domain:\s*', content)
    
    for block in blocks:
        if not block.strip():
            continue
            
        try:
            # Extract header info
            header_line = block.split('\n')[0]
            domain = ""
            dataset = ""
            task = ""
            
            if '|' in header_line:
                parts = header_line.split('|')
                for p in parts:
                    if 'Dataset:' in p: dataset = p.replace('Dataset:', '').strip()
                    if 'Task:' in p: task = p.replace('Task:', '').strip()
            
            # Extract body info
            method = "Unknown"
            samples = "0"
            accuracy = "0.00%"
            roc_auc = "NaN"
            status = "Complete"
            statusClass = "status-complete"
            
            lines = block.split('\n')
            for line in lines:
                if 'Method:' in line: method = line.split('Method:')[1].strip()
                if 'Samples processed:' in line: samples = line.split('Samples processed:')[1].strip()
                if 'Accuracy:' in line: 
                    # E.g., Accuracy: 0.00% (0/1) -> 0.00%
                    acc_str = line.split('Accuracy:')[1].strip()
                    accuracy = acc_str.split(' ')[0]
                if 'ROC AUC:' in line: roc_auc = line.split('ROC AUC:')[1].strip()

            results.append({
                "method": method,
                "task": task if task else "Unknown Task",
                "samples": samples,
                "accuracy": accuracy,
                "roc_auc": roc_auc,
                "status": status,
                "statusClass": statusClass
            })
        except Exception as e:
            print(f"Error parsing a block: {e}")
            continue

    return results

if __name__ == "__main__":
    # 1. Ensure website directory exists
    os.makedirs('website', exist_ok=True)
    
    # 2. Parse the data
    print("Parsing evaluation outputs...")
    data = parse_eval_output()
    
    # If no data is found, insert a placeholder to show it's working
    if not data:
        print("No data found! Inserting an empty state placeholder.")
        data = [{
            "method": "No Data Found",
            "task": "Run evaluate_results.py",
            "samples": "-",
            "accuracy": "-",
            "roc_auc": "-",
            "status": "Awaiting Data",
            "statusClass": "status-failed"
        }]

    # 3. Save JSON for the website to read
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
        
    print(f"Successfully updated website data at {OUTPUT_FILE}!")
