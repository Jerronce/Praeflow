#!/usr/bin/env python3
"""
Praeflow - ML Workflow Automation Platform
Pipeline orchestration and experiment tracking.
Created with dedication by Jerronce | PraeTech
"""

import json
from typing import Dict, List, Callable
from datetime import datetime

class Pipeline:
    def __init__(self, name: str):
        self.name = name
        self.steps = []
        self.results = {}
        
    def add_step(self, step_name: str, func: Callable):
        self.steps.append({'name': step_name, 'function': func})
        
    def execute(self, data):
        print(f"Executing pipeline: {self.name}")
        result = data
        for step in self.steps:
            print(f"Running step: {step['name']}")
            result = step['function'](result)
            self.results[step['name']] = result
        return result

class ExperimentTracker:
    def __init__(self):
        self.experiments = []
        
    def log_experiment(self, name: str, params: Dict, metrics: Dict):
        experiment = {
            'name': name,
            'params': params,
            'metrics': metrics,
            'timestamp': str(datetime.now())
        }
        self.experiments.append(experiment)
        
    def get_best(self, metric: str):
        if not self.experiments:
            return None
        return max(self.experiments, key=lambda x: x['metrics'].get(metric, 0))

class Workflow:
    def __init__(self):
        self.pipelines = []
        self.tracker = ExperimentTracker()
        
    def create_pipeline(self, name: str) -> Pipeline:
        pipeline = Pipeline(name)
        self.pipelines.append(pipeline)
        return pipeline

if __name__ == "__main__":
    print("Praeflow - Automate your ML workflows")
