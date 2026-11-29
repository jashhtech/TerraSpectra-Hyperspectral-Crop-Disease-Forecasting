

\# Week 2 – Data \& Dataset Pipeline



During Week 2, I investigated the UAV Maize Common Rust dataset as a potential candidate for our crop disease forecasting project. I studied its characteristics, spectral bands, data formats, licensing details, and suitability for the project. I located and inspected the existing VNIR and SWIR metadata files, examined their CSV structures and row counts, and identified semicolon-separated formatting and encoding issues. I created a dataset inspection utility to inspect directories and preview CSV files with encoding fallback support. I also worked on dataset validation to check image-mask matching, image dimensions, spectral channels, and mask values.



