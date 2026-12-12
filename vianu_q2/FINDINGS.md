CTF OSINT Geolocation Result — Vianu_CTF Q2
============================================

ANSWER (camera lat, lon):
  44.4117, 26.1481

Flag:
  Vianu_CTF{44.4117,26.1481}

Place:
  Strada Fizicienilor at / just south of #24 (Bl. 30A),
  Titan–Balta Albă, Sector 3, Bucharest, Romania.
  Camera in the roadway facing ~SSE/S toward PENNY
  (Strada Fizicienilor 28–32) at the Aleea Țăndărei /
  Camil Ressu junction.

Landmark cluster (independent of brand name):
  1. Bright red commercial volume with white monopitch /
     slanted roof at the T-junction ahead (classic Penny
     box; SV Jul 2023 also shows PENNY logo).
  2. Green+white city bus (STB) crossing that junction
     (Street View Jul 2023 at #24).
  3. Tall white ~8–10 storey block with horizontal ribbon
     windows on the RIGHT behind trees (west side /
     Bl. 30A area).
  4. Blue circular mandatory-direction sign at the junction.
  5. Wide urban street with a slight left-hand curve into
     the junction.

Building #24 geocode ( Nominatim ): 44.4117265, 26.1477516
PENNY OSM centroid:                 44.4108527, 26.1475796
Roadway camera (SV peg / answer):   44.4117, 26.1481

Ruled out:
  - PENNY Strada Luică (task instruction; composition fails).
  - Yandex reverse-image “Gazi Ethempaşa 25A, Kozyatağı,
    Istanbul” — false positive; narrow residential street.

Notes:
  - Concrete panel fence with “MLT” / red bubble “323|923”
    and white guard booth are ephemeral (not locked on
    current SV; west fence is metal picket in Jul 2023 SV).
  - Identification does not require assuming Penny a priori:
    red+white monopitch + STB + ribbon-window block +
    junction geometry uniquely fix Fizicienilor; brand
    confirmed afterward on SV.

Evidence under /opt/cursor/artifacts/:
  evidence_query_photo.jpg
  evidence_q2_query_vs_sv.png
  evidence_q2_sv_match_bus_penny.png
  evidence_q2_sv_slanted_roof.png
  evidence_q2_sv_24_looking_south.png
  evidence_q2_map_pin.png
  evidence_satellite_fizicienilor.png
  evidence_yandex_reverse.png

Confidence: 0.88 (street + landmark cluster high;
exact 4-decimal pin ±~30–40 m along roadway).
