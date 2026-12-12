# Vianu CTF Q3 — Park geolocation (WIP)

## Confirmed
- Yandex CBIR of query photo → identical/near-identical listing photos on doska.kg / re.kg / bazar.kg for land plots **AUCA / Ницца (Nice), Bishkek, Kyrgyzstan**.
- Original CDN: https://st-1.akipress.org/st_doska/74/1421074.f.jpg (watermark ДОСКА ОБЪЯВЛЕНИЙ).
- Listing: https://re.kg/.../продам-участок-бишкек-ницц-ауца-5соток... (5 соток, ~26.22×23 m survey).
- Listing map annotates **Жилой комплекс «Ницца» (ТСЖ Ницца)** with red-dot plot west of complex.
- Nice Residence: пр. Аалы Токомбаева 15/12 ≈ **42.80965, 74.62257**.
- AUCA campus ≈ **42.81169, 74.62708**.
- Asanbay / Asman Park ≈ **42.8186, 74.6192**.

## Zigzag glass building candidates
- **BC Monaco / AITO showroom**, ул. Жукеева-Пудовкина 146/1Б ≈ **42.83676, 74.61537** — Tsarik Architecture photos show clear vertical accordion/zigzag glass + copper band; phone +996 880 188 888. Walls brick (matches construction phase). Distance from Nice (~3 km) may be too far for apparent size in photo; courtyard greenspace west of Monaco is dense trees, not open lawn.
- Style twin (rejected for context): **Iskra-Park** Moscow (diamond/honeycomb glass, not park+brick construction view).
- Cityzen Tbilisi: zigzag concrete slabs during construction; not finished blue glass + red brick match yet.

## Open
- Exact name of zigzag midrise visible from Nice/Asanbay lawn.
- Exact photographer lat/lon (±20 m) on lawn looking toward zigzag + red-brick crane tower.
- Best working hypothesis: camera on/near plot west of Nice (or Asanbay park lawn) looking toward Tokombaeva skyline construction with a zigzag-glass midrise.

## Evidence paths
- /opt/cursor/artifacts/akipress_1421074.jpg
- /opt/cursor/artifacts/rekg_raw.jpg, rekg_map_enhanced.jpg
- /opt/cursor/artifacts/yandex_cbir_results_fresh.png, yandex_sites_tab.png
- /opt/cursor/artifacts/monaco_5.jpg, monaco_7.jpg, monaco_9.jpg (AITO/Monaco zigzag facade)
- /opt/cursor/artifacts/q_zigzag_hi.jpg, glass_building_crop.png
