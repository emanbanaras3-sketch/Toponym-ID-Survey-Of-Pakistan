# Expressions used for adding Toponym IDs (QGIS Field Calculator)

Pattern: 'PAK-[Province]-[Area]-' || upper(coalesce("fclass", 'GEN')) || '-' || lpad(to_string(@row_number), 5, '0')

| Area | Expression prefix |
|---|---|
| Chitral (KPK) | PAK-KP-CHT- |
| Mirpur (AJK) | PAK-AJK-MIR- |
| Samahni (AJK) | PAK-AJK-SMH- |
| Islamabad F-6 (ICT) | PAK-ICT-ISB-F6- (default 'BUILDING') |
| Shah Allah Ditta (ICT) | PAK-ICT-SAD- |
| Bherji Thakur (Sindh) | PAK-SD-BTK- |
| Mastung (Balochistan) | PAK-BA-MST- |
| Khuzdar (Balochistan) | PAK-BA-KHZ- |
| Gilgit City (GB) | PAK-GB-GLG- |
| Faisalabad (Punjab) | PAK-PB-FSD- |
| Peshawar (KPK) | PAK-KP-PSW- |
| Kallar Kahar (Punjab) | PAK-PB-KKH- |

Example (Faisalabad):


'PAK-PB-FSD-' || upper(coalesce("fclass", 'GEN')) || '-' || lpad(to_string(@row_number), 5, '0')
