#!/bin/bash

ModifyFile="ModifyBetweenRuns.py"
RunFile="RunAlgo.py"

if [ -z "$1" ]; then
    echo "Usage: $0 <argument>"
    exit 1
fi

input_arg="$1"


if [ -e "$input_arg" ]; then
    RunFile=$input_arg
else
    RunFile="RunAlgo.py"
fi


python3 "$ModifyFile" $input_arg "R1"

python3 "$RunFile" "$input_arg"

python3 "$ModifyFile" $input_arg "R2"

python3 "$RunFile" "$input_arg"

python3 "$ModifyFile" $input_arg "Reset"
#https://www.youtube.com/watch?v=LLxhCPWfBhg