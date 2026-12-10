import os

ENTRY = """Sauvage at Home (inspired-by, 20 ml at 15%)
Concentrate (3.0 ml): Calabrian bergamot FCF oil 0.90 ml; lavender oil 0.75 ml; Sichuan pepper oil 0.30 ml; star anise oil 0.09 ml (3 drops); ambroxan 10% in perfumer's alcohol 0.75 ml; vanilla absolute 0.21 ml.
Method: In a glass vial add ambroxan and vanilla first, then lavender, pepper and anise, bergamot last. Cap, swirl 1 minute. Macerate sealed in the dark 7 days, swirling daily: bergamot opens bright, peppered lavender-anise is the heart, ambroxan-vanilla the warm woody-amber base. Add concentrate to 17.0 ml perfumer's alcohol (95% ethanol) in a 20 ml spray bottle, shake gently, rest 14 more days dark and cool. Chill 2 hours and coffee-filter if cloudy.
Safety: Patch-test one spray on the inner elbow, wait 24 hours, stop if irritated. Mix ventilated with gloves, away from flames: alcohol is flammable. Avoid eyes/broken skin, never ingest; store upright, dark, cool, away from children."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
