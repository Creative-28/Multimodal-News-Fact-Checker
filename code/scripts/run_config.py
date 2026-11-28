"""Runs the experiment as configured by the specified configuration file."""

if __name__ == '__main__':
    from factcheck.eval.utils import run_experiment
    run_experiment(config_file_path="config/experiments/claimreview2024/full-llama.yaml")
