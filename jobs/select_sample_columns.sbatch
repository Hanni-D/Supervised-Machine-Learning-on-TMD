#!/bin/bash

#SBATCH --partition main                ### Specify partition name where to run a job.
#SBATCH --time 0-02:00:00               ### Job running time limit. Make sure it is not exceeding the partition time li>
#SBATCH --job-name select_sample_0             ### Name of the job. replace my_job with your desired job name
#SBATCH --output logs/select_sample-%A_%a.out             ### Output log for running job - %J is the job number variable
#SBATCH --mail-user=username@post.jce.ac.il        ### User's email for sending job status
#SBATCH --mail-type=ALL                ### Conditions when to send the email. ALL,BEGIN,END,FAIL,REQUEU,NONE

#SBATCH --gpus=1                ### number of GPUs, ask for more than 1 only if you can parallelize your code for multi>
##SBATCH --mem=32G              ### ammount of RAM memory
##SBATCH --cpus-per-task=6     ### number of CPU cores

#SBATCH --array=1-4

### Print some data to output file ###
echo `date`
echo -e "\nSLURM_JOBID:\t\t" $SLURM_JOBID
echo -e "SLURM_ARRAY_TASK_ID:\t" $SLURM_ARRAY_TASK_ID
echo -e "SLURM_JOB_NODELIST:\t" $SLURM_JOB_NODELIST "\n\n"

### Start you code below ####
module load anaconda                    ### load anaconda module (must present when working with conda environments)
source activate TMD_env                  ### activating environment, environment must be configured before running the j>
python -c "print('hello')"                          ### replace with your own command

mkdir -p logs
mkdir -p data/processed/clinical

SAMPLE=0
FILES_LIST="jobs/clinical_files.txt"

LINE=$(sed -n "${SLURM_ARRAY_TASK_ID}p" $FILES_LIST)

INPUT_FILE=$(echo $LINE | awk '{print $1}')
OUTPUT_FILE=$(echo $LINE | awk '{print $2}')

echo "Input file: $INPUT_FILE"
echo "Output file: $OUTPUT_FILE"
echo "Sample: $SAMPLE"

python -m src.clinical.select_sample_columns \
  --input "$INPUT_FILE" \
  --output "$OUTPUT_FILE" \
  --sample "$SAMPLE"