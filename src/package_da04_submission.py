"""
package_da04_submission.py
Dong goi thu muc nop bai Du an 4 theo dung quy dinh cua giang vien:
Thu muc DA04_3120225197_LarkhampangSeeda/ gom DUNG 3 FILE:
  1. DA04_3120225197_LarkhampangSeeda.docx
  2. DA04_3120225197_LarkhampangSeeda_Nguon.zip
  3. DA04_3120225197_LarkhampangSeeda_Slide.pptx
"""

import os
import shutil
import zipfile

SUBMISSION_DIR = "DA04_3120225197_LarkhampangSeeda"
DOCX_SRC = os.path.join("report", "DA04_3120225197_LarkhampangSeeda.docx")
SLIDE_SRC = os.path.join("products", "slide", "DA04_3120225197_LarkhampangSeeda_Slide.pptx")

DOCX_DST = os.path.join(SUBMISSION_DIR, "DA04_3120225197_LarkhampangSeeda.docx")
ZIP_DST = os.path.join(SUBMISSION_DIR, "DA04_3120225197_LarkhampangSeeda_Nguon.zip")
SLIDE_DST = os.path.join(SUBMISSION_DIR, "DA04_3120225197_LarkhampangSeeda_Slide.pptx")

FILES_TO_PACK = [
    # Data (raw + processed)
    "data/raw/nasa_power_danang_2001_2025_raw.csv",
    "data/raw/nasa_power_danang_2001_2025_raw.json",
    "data/raw/checksums.sha256",
    "data/processed/danang_climate_clean_daily.csv",
    "data/processed/danang_climate_monthly.csv",
    "data/processed/danang_climate_annual.csv",
    "data/processed/preprocessing_log.json",
    "data/processed/statistical_results_summary.json",
    # Executed Jupyter Notebook
    "notebooks/01_danang_climate_fair_analysis.ipynb",
    # Clean DA04 Source Code
    "src/analyze_climate.py",
    "src/generate_notebook.py",
    "src/build_dmp_doc.py",
    "src/build_poster_a1.py",
    "src/build_da04_word_report.py",
    "src/build_da04_slide.py",
    "src/package_da04_submission.py",
    # FAIR Products & Documentation
    "products/README.md",
    "products/requirements.txt",
    "products/HuongDan_VanDap_5Phut.md",
    "products/dmp/DMP_DaNang_NASA_POWER.pdf",
    "products/dmp/DMP_DaNang_NASA_POWER.docx",
    "products/dmp/metadata.json",
    "products/dmp/data_dictionary.csv",
    "products/poster/Poster_A1_DaNang_Climate_FAIR.pdf",
    "products/poster/poster_a1.html",
    "products/figures/fig1_fair_and_pipeline.png",
    "products/figures/fig2_temperature_trend_25y.png",
    "products/figures/fig3_seasonal_comparison_distributions.png",
    "products/figures/fig4_assumptions_and_outliers_sensitivity.png",
    "products/figures/fig5_correlation_and_dag_causality.png",
    # Report & Bibliography
    "report/DA04_3120225197_LarkhampangSeeda.pdf",
    "report/DA04_3120225197_LarkhampangSeeda.docx",
    "report/references.bib",
]


def main():
    if os.path.exists(SUBMISSION_DIR):
        shutil.rmtree(SUBMISSION_DIR)
    os.makedirs(SUBMISSION_DIR, exist_ok=True)

    for src in (DOCX_SRC, SLIDE_SRC):
        if not os.path.exists(src):
            raise FileNotFoundError(f"Missing required deliverable: {src}")

    shutil.copy2(DOCX_SRC, DOCX_DST)
    shutil.copy2(SLIDE_SRC, SLIDE_DST)

    missing = []
    with zipfile.ZipFile(ZIP_DST, "w", zipfile.ZIP_DEFLATED) as zf:
        for rel_path in FILES_TO_PACK:
            if os.path.exists(rel_path):
                zf.write(rel_path, arcname=rel_path)
            else:
                missing.append(rel_path)

    if missing:
        raise FileNotFoundError(f"Missing files for zip: {missing}")

    items = sorted(os.listdir(SUBMISSION_DIR))
    print(f"Thu muc nop bai: {SUBMISSION_DIR} ({len(items)} file)")
    for name in items:
        fpath = os.path.join(SUBMISSION_DIR, name)
        size_kb = os.path.getsize(fpath) / 1024.0
        print(f"  - {name}: {size_kb:.1f} KB")

    if len(items) != 3:
        raise RuntimeError(f"Expected exactly 3 files in {SUBMISSION_DIR}, found {len(items)}")


if __name__ == "__main__":
    main()
