import os
import time
import sys
import json

# Ensure the medagentboard module can be imported
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from medagentboard.ehr.multi_agent_reconcile import process_item

def main():
    print("=" * 70)
    print("🏥 Interactive ReConcile Consultation (Weighted Multi-Agent) 🏥")
    print("=" * 70)
    
    # We use gemini-1.5-flash for all 3 simulated agents (higher API rate limits)
    model = "gemini-1.5-flash"
    agent_configs = [
        {"agent_id": "Doctor Alpha", "model_key": model},
        {"agent_id": "Doctor Beta", "model_key": model},
        {"agent_id": "Doctor Gamma", "model_key": model}
    ]
    max_rounds = 2 # standard rounds for discussion
    
    while True:
        print("\nEnter patient EHR description (Press Enter twice to submit, or type 'quit'):")
        
        # Read multiline input
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
                
            if line.strip().lower() == 'quit':
                print("Exiting...")
                return
            if line.strip() == '':
                if lines: # empty line finishes paragraph if we already have content
                    break
                else:     # Skip empty lines at the very beginning
                    continue
            lines.append(line)
            
        question = "\n".join(lines).strip()
        if not question:
            continue
            
        print("\nProcessing your query... Please wait for the multi-round discussion.")
        
        item = {
            "qid": f"interactive_{int(time.time())}",
            "question": question
        }
        
        try:
            # Process the item using Reconcile framework
            result = process_item(
                item,
                agent_configs=agent_configs,
                max_rounds=max_rounds
            )
            
            print("\n" + "=" * 70)
            print("🩺 Final ReConcile Decision")
            print("=" * 70)
            print(f"Aggregated Probability Prediction (0 to 1): {result.get('predicted_value', 'Unknown'):.3f}")
            
            history = result.get('case_history', {})
            print(f"Rounds completed: {history.get('discussion_history', [-1])[-1].get('rounds_completed', 'N/A')}")
            print("Consensus reached: Yes" if history.get('consensus_reached') else "Consensus reached: No")
            print("\nTo see the full step-by-step reasoning and discussion, checking the detailed JSON logs is recommended.")
            print("=" * 70)
            
        except Exception as e:
            print(f"An error occurred during consultation: {e}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting...")
        sys.exit(0)
