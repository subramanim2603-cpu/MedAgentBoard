import os
import time
import sys

# Ensure the medagentboard module can be imported
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from medagentboard.ehr.multi_agent_medagent import process_ehr_item, detect_task_type

def main():
    print("=" * 60)
    print("🏥 Interactive MedAgent Consultation 🏥")
    print("=" * 60)
    
    # We use gemini-1.5-flash as the default since it has a higher free tier rate limit
    model = "gemini-1.5-flash"
    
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
            
        print("\nProcessing your query... Please wait as the doctors consult. This may take 15-30 seconds.")
        
        item = {
            "qid": f"interactive_{int(time.time())}",
            "question": question
        }
        
        try:
            # Process the item using MedAgent framework
            result = process_ehr_item(
                item,
                model_key=model,
                meta_model_key=model,
                decision_model_key=model
            )
            
            task_type = detect_task_type(question)
            
            print("\n" + "=" * 60)
            print("🩺 Final Decision")
            print("=" * 60)
            print(f"Task type detected: {task_type}")
            ans = result.get('final_decision', {})
            print(f"Predicted Likelihood (0 to 1): {ans.get('answer', 'Unknown')}")
            print(f"\nExplanation:\n{ans.get('explanation', 'No explanation provided.')}")
            print("=" * 60)
            
        except Exception as e:
            print(f"An error occurred during consultation: {e}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting...")
        sys.exit(0)
