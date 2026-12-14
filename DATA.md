# The radar data

No radar scene is stored in this repository. All of them are open data, free to download without an account, under the CC BY 4.0 licence. The small arrays in the test folders (`.npz`, `.npy`) are crops and results computed from these scenes.

Capella Space and Umbra are the two open data sources named by the Khafre Project in its statement of 16 March 2025.

## Capella Space Open Data

Registry, https://registry.opendata.aws/capella_opendata/
Catalogue, https://capella-open-data.s3.amazonaws.com/stac/catalog.json

| Scene | What | Size |
|---|---|---|
| `CAPELLA_C13_SP_SLC_HH_20241004001939_20241004002012` | Khufu, 4 October 2024, complex image | 3.6 GB |
| `CAPELLA_C13_SP_SLC_HH_20240916215711_20240916215743` | Khufu, 16 September 2024, complex image | 3.1 GB |
| `CAPELLA_C13_SP_CPHD_HH_20241004001939_20241004002012` | Khufu, 4 October 2024, raw pulses | 39.2 GB |

Each file is at `https://capella-open-data.s3.amazonaws.com/data/YEAR/MONTH/DAY/SCENE/SCENE.tif`, with month and day written without the leading zero, and `.cphd` for the raw pulses. Example.

```
https://capella-open-data.s3.amazonaws.com/data/2024/10/4/CAPELLA_C13_SP_SLC_HH_20241004001939_20241004002012/CAPELLA_C13_SP_SLC_HH_20241004001939_20241004002012.tif
```

## ICEYE Open Data

Registry, https://registry.opendata.aws/iceye-opendata/
Catalogue, https://iceye-open-data-catalog.s3.amazonaws.com/catalog.json

| Scene | What |
|---|---|
| `ICEYE_STQ4S3_20250602T202139Z_4806740_X50_SLEDP` | Giza, 2 June 2025, Dwell Precise, complex image of 10 GB |

Scene card, https://iceye-open-data-catalog.s3.amazonaws.com/stac-items/2025/06/ICEYE_STQ4S3_20250602T202139Z_4806740_X50_SLEDP.json

## Umbra Open Data

Registry, https://registry.opendata.aws/umbra-open-data/
Bucket, https://umbra-open-data-catalog.s3.amazonaws.com/ under `sar-data/tasks/ad hoc/Pyramids of Giza/` and `sar-data/tasks/ad hoc/Mosul Dam. Iraq/`

| Scene | What |
|---|---|
| `2023-02-07-07-58-27_UMBRA-05` | Giza, complex image and raw pulses |
| `2023-02-08-07-54-55_UMBRA-04` | Giza, raw pulses |
| `2023-03-08-07-57-53_UMBRA-04` | Giza, complex image |
| `2023-08-08-18-30-59_UMBRA-05` | Mosul dam, complex image and raw pulses |

## What is not public

The 2022 paper used COSMO-SkyMed scenes of the Italian Space Agency. They are not open data and I do not have them. No test here uses them.

## Credits

Capella Space Synthetic Aperture Radar Open Dataset. ICEYE Open Data. Umbra Open Data Program. All under CC BY 4.0.
