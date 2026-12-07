"""
Toponym ID generator - Survey of Pakistan internship.

Python equivalent of the QGIS Field Calculator expression:
'PAK-XX-AREA-' || upper(coalesce("fclass", 'GEN')) || '-' ||
lpad(to_string(@row_number), 5, '0')

Usage:
    python toponym_id.py input.shp faisalabad output.gpkg
"""
import sys
import geopandas as gpd

# Area prefixes (same as the QGIS expressions) and default feature class
AREAS = {
    "chitral": ("PAK-KP-CHT", "GEN"),
    "mirpur": ("PAK-AJK-MIR", "GEN"),
    "samahni": ("PAK-AJK-SMH", "GEN"),
    "islamabad_f6": ("PAK-ICT-ISB-F6", "BUILDING"),
    "shah_allah_ditta": ("PAK-ICT-SAD", "GEN"),
    "bherji_thakur": ("PAK-SD-BTK", "GEN"),
    "mastung": ("PAK-BA-MST", "GEN"),
    "khuzdar": ("PAK-BA-KHZ", "GEN"),
    "gilgit": ("PAK-GB-GLG", "GEN"),
    "faisalabad": ("PAK-PB-FSD", "GEN"),
    "peshawar": ("PAK-KP-PSW", "GEN"),
    "kallar_kahar": ("PAK-PB-KKH", "GEN"),
}


def add_toponym_ids(gdf, area):
    prefix, default = AREAS[area]
    if "fclass" not in gdf.columns:
        gdf["fclass"] = None
    fclass = gdf["fclass"].fillna(default).astype(str).str.upper()
    fclass = fclass.replace("", default)
    index = range(1, len(gdf) + 1)  # same as @row_number (starts at 1)
    gdf["Toponym_ID"] = [
        f"{prefix}-{fc}-{i:05d}" for fc, i in zip(fclass, index)
    ]
    return gdf


def main():
    if len(sys.argv) != 4 or sys.argv[2] not in AREAS:
        print("Usage: python toponym_id.py input.shp area output.gpkg")
        print("Areas:", ", ".join(AREAS))
        sys.exit(1)

    src, area, out = sys.argv[1:]
    gdf = gpd.read_file(src)
    gdf = add_toponym_ids(gdf, area)
    gdf.to_file(out, driver="GPKG")

    print(f"{len(gdf)} features written to {out}")
    print("\nFeature count by class:")
    print(gdf["fclass"].fillna("GEN").value_counts().to_string())
    print("\nSample IDs:")
    print(gdf["Toponym_ID"].head().to_string(index=False))


if _name_ == "_main_":
    main()
