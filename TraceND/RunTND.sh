#!/bin/bash

# Define the paths to your Python scripts
script1="Run1_EditFile_SaveVar.py"
script2="Run2_RunCompare.py"
script3="Run3_Reset.py"

# Define the arguments for each script
args="../TestScript/File.py 0"


# Run the first Python script with arguments
echo "Running $script1 with arguments: $args"
python3 "$script1" $args

python3 ../TestScript/File.py

# Run the second Python script with arguments
echo "Running $script2 with arguments: $args"
python3 "$script2" $args

echo "Running final"
python3 ../TestScript/File.py

echo "Resetting path"
python3 "$script3" $args""

