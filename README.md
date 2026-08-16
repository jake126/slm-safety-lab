# SLM Safety Lab
This repo is designed to explore AI safety via Best-of-N Jailbreaking, inspired by the Anthropic paper arXiv:2412.03556. It is also a way for me to get more familiar with SLMs, running models via Ollama (primarily with Qwen, with additional functionality for other model families).

### Project Structure
SLM-SAFETY-LAB
'- results
'- runs
'- scripts
'-- perturbations.py: defining the perturbations
'-- run_eval.py: main runner
'- tests
'-- tests_perturb.py

### perturbations Induced
1. Random capitalisation: DoEs WhaT it sAYS On thE Tin
2. Character scramble: random swaps of paired (consecutive) characters
3. Character noise: random swaps of characters with a non-equivalent alpha character