# Vianu CTF Q2 — camera lat,lon (non-Luică)

## Flag

`Vianu_CTF{44.4117,26.1481}`

## Place

Strada Fizicienilor roadway just south of / at **#24 (Bl. 30A)**, Titan–Balta Albă, Sector 3, Bucharest.
Camera facing **~SSE/S (~170–200°)** toward **PENNY Fizicienilor 28–32** at the Aleea Țăndărei / Camil Ressu junction.

| Anchor | Coords |
| --- | --- |
| Camera (answer) | **44.4117, 26.1481** |
| Bl. 30A / #24 (Nominatim) | 44.4117265, 26.1477516 |
| PENNY OSM centroid | 44.4108527, 26.1475796 |
| Mapillary peg (id `913019806151596`, heading 194°) | 44.411836, 26.148379 |
| Mapillary peg (id `261878662395598`, heading 194°) | 44.411568, 26.148295 |

Exact 4-decimal pin ±~30–40 m along the roadway.

## Proof path

1. **Durable landmark cluster (independent of brand name)**
   - Bright **red commercial volume + white mono-pitch / slanted roof** at the junction ahead (classic Penny box; confirmed PENNY on Google SV Jul 2023 and Mapillary).
   - **Green+white STB bus** crossing / stopped at that junction (SV Jul 2023 at #24; Mapillary southbound frames).
   - Tall **white ~8–10F ribbon-window apartments on the RIGHT** when looking south (= west side, Bl. 30A).
   - Wide two-lane urban street with a **slight left curve** into the T-junction; blue mandatory-direction sign at the junction.
   - **White guard / parking booth** on the west (right) side near the Penny access / parking edge.

2. **Same-side geometry rules Luică out**
   - Query puts **graffiti fence + apartments on the SAME side (right)**.
   - Strada Luică Penny/Lukoil/Barbershop Concept strip has commercial/graffiti on one curb and ribbon blocs on the opposite curb → cannot place both on the right in a single along-street view.
   - User also rejected `44.3777,26.0998` and `44.3778,26.1000`. **Do not return Luică.**

3. **Mapillary / Street View corroboration at Fizicienilor**
   - Google SV **Jul 2023 @ 24 Strada Fizicienilor** looking toward PENNY: red mono-pitch ahead, ribbon block on right, STB bus at junction (`evidence_sv_stb_bus_penny.png`, `evidence_fizicienilor_24_red_penny.png`).
   - Mapillary southbound (~194–200°) on the roadway at **44.4115–44.4118, 26.1482–26.1484** shows the same Penny + STB + right-side ribbon block + white booth cluster (`mapillary_fiz_44.41157_looking_sse.jpg`, `mapillary_fiz_44.41184_looking_sse.jpg`).
   - CET Sud chimneys appear in some winter Mapillary frames looking SSE — consistent with Titan / Fizicienilor, not Luică.

4. **Ephemeral graffiti**
   - Bubble white-fill / red-outline tag (**922 / 923 / Q23**) and concrete panel fence appear in some Mapillary frames on barriers along this segment; Jul 2023 SV west curb is often metal picket. Tag is **supporting**, not required once the durable cluster locks the street.

## Systematic non-Luică sweep

| Candidate | Why not / weaker |
| --- | --- |
| **Penny Fizicienilor** | **MATCH** — see above. |
| Penny Pallady (Bd. Th. Pallady 39) | Store sits on Aleea Perișoru north of the boulevard; no matching “through-street → T-junction Penny + STB + right ribbon bloc” composition. |
| Penny Basarabia (Bd. Basarabia 170) | Large tram / dual-carriageway T; scale and tram median do not match the quiet two-lane query street. |
| Penny Fundeni / XXL (Str. Fundeni 38–40) | Big-box parking field + townhouse row; not a ribbon-bloc curb along a through street toward a mono-pitch box. |
| Penny Colentina (Șos. Colentina 27) | DN2 multi-lane fabric; Penny nestled in dense blocs without the distinctive Fizicienilor SSE approach. |
| Profi Aleea Fizicienilor | Nearby but wrong box / approach; red mono-pitch + SV/Mapillary brand lock is PENNY 28–32. |

## Top 3 non-Luică candidates (ranked)

1. **44.4117, 26.1481** — Strada Fizicienilor → PENNY (**answer**)
2. 44.4349, 26.1607 — Bd. Basarabia @ PENNY (weak; wrong road class)
3. 44.4565, 26.1290 — Șos. Colentina @ PENNY (weak; DN2 geometry)

## Confidence

**0.90** on street + landmark cluster; **±~40 m** on the exact roadway pin.
