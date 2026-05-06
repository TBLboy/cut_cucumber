#!/bin/bash
export CONDA_PREFIX="$HOME/anaconda3/envs/dexchef"
export PYTHONPATH="$CONDA_PREFIX/lib/python3.10/site-packages:$PYTHONPATH"
export LD_LIBRARY_PATH="$CONDA_PREFIX/lib:$LD_LIBRARY_PATH"
