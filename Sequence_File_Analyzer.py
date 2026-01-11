from Bio import SeqIO
import pandas as pd
file_path = "/home/dev_max/BRCA1GENE.fasta"
fasta_record = [

]
for record in SeqIO.parse(file_path,"fasta"):
    fasta_record.append(
        {
            "Id": record.id,
            "Sequence": (str(record.seq)).upper(),
            "Description": record.description,
            "Sequence Length": len(str(record.seq))
        }
    )

def percentage_gc(sequence):
    if not sequence:
        return 0.0
    
    G_count = sequence.count("G")
    C_count = sequence.count("C")
    GC_percentage = ((G_count + C_count)/len(sequence))*100

    return f"{GC_percentage:.2f}%"

def csv_file():
    df = pd.DataFrame(
        {
            "Sequence_ID":[sequence_ID["Id"] for sequence_ID in fasta_record],
            "Length":[sequence_length["Sequence Length"] for sequence_length in fasta_record],
            "GC_Content":[percentage_gc(sequencestr["Sequence"]) for sequencestr in fasta_record],
            "A":[(a_content["Sequence"]).count("A") for a_content in fasta_record],
            "C":[(a_content["Sequence"]).count("C") for a_content in fasta_record],
            "T":[(a_content["Sequence"]).count("T") for a_content in fasta_record],
            "G":[(a_content["Sequence"]).count("G") for a_content in fasta_record],
        }
    )

    df.to_csv("output_tsv5.csv",index=False)

csv_file()
