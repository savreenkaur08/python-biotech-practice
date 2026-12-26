def calculate_GC_content(dna):
  dna= = dna.strip().upper()
gc_count = dna.count("G") + dna.count("C")
gc_percent = (gc_count / len(dna))*100
return round(gc_percent, 2)
