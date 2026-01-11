# FASTQ Sequence Analysis Script - README

## Overview
This Python script processes FASTA files containing genetic sequences (specifically BRCA1 gene data), analyzes nucleotide composition, calculates GC content, and exports the results to a CSV file.

## Dependencies
```bash
pip install biopython pandas
```

## Input Requirements
- **File Format**: FASTA format (.fasta extension)
- **Content**: DNA sequences with standard nucleotide codes (A, T, C, G)
- **File Location**: Update `file_path` variable in the script to point to your FASTA file

## Code Structure

### 1. FASTA File Processing
```python
file_path = "/home/dev_max/BRCA1GENE.fasta"
```
- **Modify this path** to match your local file location
- The script reads all records from the FASTA file using Bio.SeqIO

### 2. Data Structure
Each FASTA record is stored as a dictionary with:
- `Id`: Sequence identifier
- `Sequence`: DNA sequence (converted to uppercase)
- `Description`: Full sequence description
- `Sequence Length`: Length of the sequence in base pairs

### 3. Key Functions

#### `percentage_gc(sequence)`
- **Purpose**: Calculates GC content percentage
- **Input**: DNA sequence string
- **Output**: Formatted percentage string (e.g., "42.15%")
- **Calculation**: (G_count + C_count) / total_length × 100

#### `csv_file()`
- **Purpose**: Creates and exports analysis results
- **Output File**: `output_tsv5.csv` (CSV format, despite the name)
- **Output Columns**:
  - Sequence_ID: Original FASTA record ID
  - Length: Sequence length in base pairs
  - GC_Content: GC percentage
  - A, C, T, G: Individual nucleotide counts

## Usage Instructions

### Basic Execution
1. Ensure dependencies are installed
2. Update the `file_path` variable to your FASTA file location
3. Run the script:
```bash
python script_name.py
```

### Expected Output
- Console: No output (silent execution)
- File: `output_tsv5.csv` in the current working directory

## Customization Points

### 1. Change Output File Name/Location
Modify the `df.to_csv()` line:
```python
df.to_csv("your_filename.csv", index=False)
```

### 2. Add Additional Analyses
Insert new columns in the DataFrame creation:
```python
"New_Column": [calculation_function(record["Sequence"]) for record in fasta_record]
```

### 3. Process Multiple Files
Wrap the main logic in a function and call it for each file:
```python
def process_fasta_file(file_path):
    # Existing code here
    return df
```

## Important Notes

### Critical Bug Fix Required
**Line 9 has a serious error**:
```python
"Sequence": (str(record.seq)).upper,  # WRONG: missing parentheses
```
**Correct to**:
```python
"Sequence": (str(record.seq)).upper(),  # RIGHT: call the method
```

### File Name Inconsistency
- The function creates `output_tsv5.csv` (CSV format)
- The name suggests TSV but it's actually CSV
- Consider renaming to avoid confusion

## Error Handling
The current script lacks error handling. Consider adding:
- File existence validation
- Empty sequence checking
- Invalid nucleotide character handling
- Directory write permissions checking

## Sample Output
```
Sequence_ID,Length,GC_Content,A,C,T,G
BRCA1_Human,1000,42.15%,250,200,350,200
```

## Performance Considerations
- Suitable for moderate-sized FASTA files
- For very large files (>100MB), consider streaming processing
- Memory usage scales with number of sequences

## Troubleshooting

### Common Issues
1. **"ModuleNotFoundError"**: Install missing packages with pip
2. **File not found**: Verify `file_path` is correct
3. **Empty output**: Check if FASTA file is properly formatted
4. **Incorrect counts**: Ensure `.upper()` is called on sequence

### Debugging Tips
- Add print statements to verify file reading
- Check intermediate data structures
- Validate sequence string conversion

## Extension Ideas
1. Add command-line argument parsing for file paths
2. Implement support for RNA sequences (U instead of T)
3. Add sequence translation to amino acids
4. Include statistical summaries
5. Add visualization options (plots, charts)

## Version Information
- Designed for Python 3.6+
- BioPython 1.78+
- Pandas 1.0+

## Author & Maintenance
- Script requires the bug fix mentioned above
- Consider adding docstrings for better documentation
- Add logging instead of silent execution