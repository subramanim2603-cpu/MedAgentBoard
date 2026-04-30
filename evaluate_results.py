import os
import json
import glob
from collections import defaultdict
try:
    from sklearn.metrics import roc_auc_score
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

def evaluate_results(logs_dir="logs"):
    if not os.path.exists(logs_dir):
        print(f"Logs directory '{logs_dir}' not found.")
        return

    # Dictionary to hold results: {(dataset, task, method): {"y_true": [], "y_pred": [], "y_prob": [], "correct": 0, "total": 0}}
    stats = defaultdict(lambda: {"y_true": [], "y_pred": [], "y_prob": [], "correct": 0, "total": 0})

    # Walk through the logs directory
    for root, _, files in os.walk(logs_dir):
        for file in files:
            if not file.endswith('.json'):
                continue
            
            file_path = os.path.join(root, file)
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                # Extract path components to figure out dataset, task, method
                # Expected: logs/ehr/mimic-iv/mortality/ColaCare/...
                # Expected: logs/medqa/PubMedQA/multiple_choice/ColaCare_diverseLLMs/...
                parts = os.path.normpath(root).split(os.sep)
                domain = None
                
                if 'ehr' in parts:
                    idx = parts.index('ehr')
                    if len(parts) > idx + 3:
                        dataset = parts[idx + 1]
                        task = parts[idx + 2]
                        method = parts[idx + 3]
                        domain = 'ehr'
                elif 'medqa' in parts:
                    idx = parts.index('medqa')
                    if len(parts) > idx + 3:
                        dataset = parts[idx + 1]
                        task = parts[idx + 2]
                        method = parts[idx + 3]
                        domain = 'medqa'
                
                if domain is None:
                    continue

                key = (domain, dataset, task, method)
                
                # EHR tasks
                if domain == 'ehr':
                    y_true = data.get("ground_truth")
                    
                    if "predicted_class" in data:
                        y_pred = data.get("predicted_class")
                        y_prob = data.get("predicted_probability")
                    elif "predicted_value" in data:
                        val = data.get("predicted_value")
                        if val is not None:
                            try:
                                y_prob = float(val)
                                y_pred = 1 if y_prob >= 0.5 else 0
                            except:
                                y_prob = 0.0
                                y_pred = 0
                        else:
                            y_pred = None
                            y_prob = None
                    else:
                        y_pred = None
                        y_prob = None
                    
                    if y_true is not None and y_pred is not None:
                        stats[key]["y_true"].append(int(y_true))
                        stats[key]["y_pred"].append(int(y_pred))
                        stats[key]["y_prob"].append(float(y_prob) if y_prob else 0.0)
                        stats[key]["total"] += 1
                        if int(y_true) == int(y_pred):
                            stats[key]["correct"] += 1

                # MedQA tasks
                elif domain == 'medqa':
                    y_true = data.get("ground_truth")
                    y_pred = data.get("predicted_answer")
                    
                    if y_true and y_pred:
                        stats[key]["y_true"].append(str(y_true).upper())
                        stats[key]["y_pred"].append(str(y_pred).upper())
                        stats[key]["total"] += 1
                        if str(y_true).upper() == str(y_pred).upper():
                            stats[key]["correct"] += 1

            except Exception as e:
                print(f"Error processing {file_path}: {e}")

    print("\n" + "="*80)
    print("MedAgentBoard Evaluation Results")
    print("="*80 + "\n")
    
    if not stats:
        print("No valid result JSON files found in the logs directory.")
        print("Wait for the experiment scripts to finish producing output logs.")
        print("="*80)
        return

    # Print results
    for key, metrics in sorted(stats.items()):
        domain, dataset, task, method = key
        total = metrics["total"]
        if total == 0:
            continue
            
        correct = metrics["correct"]
        accuracy = (correct / total) * 100
        
        print(f"Domain: {domain.upper()} | Dataset: {dataset} | Task: {task}")
        print(f"  |- Method: {method}")
        print(f"  |- Samples processed: {total}")
        print(f"  |- Accuracy: {accuracy:.2f}% ({correct}/{total})")
        
        if domain == 'ehr' and HAS_SKLEARN:
            if len(set(metrics["y_true"])) > 1:
                try:
                    auc = roc_auc_score(metrics["y_true"], metrics["y_prob"])
                    print(f"  |- ROC AUC:  {auc:.4f}")
                except Exception:
                    pass # E.g., other issues with the batch
            else:
                print("  |- ROC AUC:  N/A (needs more samples with both classes)")
        print("-" * 60)

if __name__ == "__main__":
    evaluate_results()
