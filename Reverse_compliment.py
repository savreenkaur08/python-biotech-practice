dna = dna.strip().upper()
complement_map = {"A":"T","T":"A","C":"G","G":"C"}
complement = "".join(compliment_map[base] for base in dna)
return complement[::-1]
