$EHR_DATASETS = @("mimic-iv", "tjh")

Write-Host "Starting EHR experiments (with --limit 5 to save time and using Gemini API since it's the only active key in your .env)..."

foreach ($dataset in $EHR_DATASETS) {
    if ($dataset -eq "mimic-iv") {
        $tasks = @("mortality", "readmission")
    } else {
        $tasks = @("mortality")
    }

    # 1. ColaCare
    foreach ($task in $tasks) {
        Write-Host "Running ColaCare: dataset=$dataset, task=$task"
        python -m medagentboard.ehr.multi_agent_colacare --dataset $dataset --task $task --limit 2 --meta_model gemini-2.5-flash --doctor_models gemini-2.5-flash gemini-2.5-flash gemini-2.5-flash
    }
}

foreach ($dataset in $EHR_DATASETS) {
    if ($dataset -eq "mimic-iv") {
        $tasks = @("mortality", "readmission")
    } else {
        $tasks = @("mortality")
    }

    # 2. MedAgent
    foreach ($task in $tasks) {
        Write-Host "Running MedAgent: dataset=$dataset, task=$task"
        python -m medagentboard.ehr.multi_agent_medagent --dataset $dataset --task $task --limit 2 --model gemini-2.5-flash --meta_model gemini-2.5-flash --decision_model gemini-2.5-flash
    }
}

foreach ($dataset in $EHR_DATASETS) {
    if ($dataset -eq "mimic-iv") {
        $tasks = @("mortality", "readmission")
    } else {
        $tasks = @("mortality")
    }

    # 3. ReConcile
    foreach ($task in $tasks) {
        Write-Host "Running ReConcile: dataset=$dataset, task=$task"
        python -m medagentboard.ehr.multi_agent_reconcile --dataset $dataset --task $task --limit 2 --agents gemini-2.5-flash gemini-2.5-flash gemini-2.5-flash
    }
}

Write-Host "All EHR experiments using Gemini-Flash completed!"
