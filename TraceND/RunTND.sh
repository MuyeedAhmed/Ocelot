#!/bin/bash

# Define the paths to your Python scripts
script1="ModifyBetweenRuns.py"


# Define the arguments for each script
args="../TestScript/File.py 0"


# Run the first Python script with arguments
echo "Running $script1 with arguments: $args"
python3 "$script1" $args

python3 ../TestScript/File.py

# Run the second Python script with arguments
echo "Running $script2 with arguments: $args"
python3 "$script1" $args

echo "Running final"
python3 ../TestScript/File.py

echo "Resetting path"
python3 "$script1" $args""

