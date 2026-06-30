genetic_code = {
    "ATG": "M",
    "TTT": "F",
    "TTC": "F",
    "GCT": "A",
    "GCC": "A",
    "GCA": "A",
    "GCG": "A",
    "TAA": "STOP",
    "TAG": "STOP",
    "TGA": "STOP"
}

def dna_to_protein(sequence):

    protein = ""

    for i in range(0, len(sequence), 3):
        codon = sequence[i:i+3]

        if codon in genetic_code:
            amino_acid = genetic_code[codon]

            if amino_acid == "STOP":
                break

            protein += amino_acid

    return protein