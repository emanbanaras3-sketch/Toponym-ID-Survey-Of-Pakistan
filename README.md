# Toponym ID Coding – Survey of Pakistan Internship

**Interns:** Nafeesa Habib, Eman Banaras, Ayesha Bibi
**Institute:** University of Gujrat, Hafiz Hayat Campus, Gujrat
**Department:** Cartography and GIS Section, Survey of Pakistan
**Supervisor:** Dr. Munir Ahmad

## Overview
OpenStreetMap (OSM) vector data was extracted for urban and rural study areas
across Pakistan. Each feature is assigned a unique Toponym_ID, a Feature_Type
and an Amenity value using Python logic and QGIS Field Calculator expressions.

## Study areas
Islamabad F-6, Mastung, Peshawar, Samahni, Mirpur, Bherji Thakur,
Gilgit City, Shah Allah Ditta, Faisalabad, Chitral, Kallar Kahar, Khuzdar

## Toponym ID format
PAK-[Province]-[Area]-[fclass]-[5-digit index]
Example: PAK-PB-FSD-GEN-00001

## Repository contents
- `scripts/` : Python code for ID generation and urban-rural comparison
- `toponym_id_expressions.md` : QGIS expressions used for each study area
- `docs/` : final internship report and Toponym ID standards summary

## Tools used
Python 3, QGIS, ArcGIS (ArcMap), VS Code, Microsoft Excel, OpenStreetMap
