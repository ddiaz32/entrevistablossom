from fractions import Fraction

def render_score(notes):
    notes.sort(key=lambda x: x["index"])
    
    duraciones = []
    notas = []
    
    for n in notes:
        dur = n["properties"]["duration"]
        nota = n["note"].capitalize()
        
        dur_str = dur
        width = max(len(dur_str), len(nota))
        
        duraciones.append(dur_str.center(width))
        notas.append(nota.center(width))
        
    print(" | ".join(duraciones))
    print(" | ".join(notas))
    

ent = [
    {"index":3, "note": "do", "properties": {"duration":"1/4"}},
    {"index":1, "note": "mi", "properties": {"duration":"1/2"}},
    {"index":3, "note": "sol", "properties": {"duration":"1/4"}},
]

render_score(ent)