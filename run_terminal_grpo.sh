#!/bin/bash
source ~/miniconda3/etc/profile.d/conda.sh
conda activate areal

cd /home/eggbutler/arealDemo/AReaL
mkdir -p /tmp/areal/experiments /tmp/areal/name_resolve

python3 -m areal.launcher.local \
    /home/eggbutler/arealDemo/terminal_grpo.py \
    --config /home/eggbutler/arealDemo/terminal_grpo.yaml \
    experiment_name=terminal-command-grpo \
    trial_name=trial0

