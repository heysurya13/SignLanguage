"""Main script to run ASL GNN training and evaluation."""
import subprocess
import sys

def run_command(cmd):
    print(f"Running: {cmd}")
    result = subprocess.run(cmd, shell=True, cwd='.')
    if result.returncode != 0:
        print(f"Command failed: {cmd}")
        sys.exit(1)

def main():
    print("ASL GNN Pipeline")
    
    # 1. Preprocess data (dummy for now)
    print("Step 1: Generating dummy data")
    run_command("python gen_dummy_asl.py")
    
    # 2. Train model
    print("Step 2: Training GNN")
    run_command("python model/train_gnn.py --epochs 10")
    
    # 3. Evaluate
    print("Step 3: Evaluating")
    run_command("python model/evaluate_gnn.py")
    
    # 4. Inference
    print("Step 4: Inference")
    run_command("python model/inference_gnn.py")
    
    print("All steps completed!")

if __name__ == '__main__':
    main()