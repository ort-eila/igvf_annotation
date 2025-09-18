# config.py
from pathlib import Path

# ========= INPUT FOLDER =========
INPUT_DIR = Path("in_IGVF0")  # base input folder

# ========= INPUT FILES =========
H5AD_FILE = INPUT_DIR / "IGVFFI5144GDQB.h5ad"          # RNA matrix (AnnData)
FRAG_FILE = INPUT_DIR / "IGVFFI6722CCZW.bed.gz"        # ATAC fragments (bed.gz)
ANN_FILE  = INPUT_DIR / "final_anno_bc.tsv"   # Updated annotation (TSV)

# ========= LABEL COLUMN =========
LABEL_COL = "annotation"
BARCODE_COL = "cellBC"

# ========= BEHAVIOR FLAGS =========
# Control whether to flip order from SAMPLE_CELL → CELL_SAMPLE
# (e.g. IGVFSM2682GVVD_AAACAGCCAAACAACA → AAACAGCCAAACAACA_IGVFSM2682GVVD)

FLIP_BARCODE_ORDER_ANNOTATION = False   # affects norm_ann_barcode()
FLIP_BARCODE_ORDER_RNA        = False  # affects norm_h5ad_barcode()
FLIP_BARCODE_ORDER_ATAC       = False  # affects norm_frag_barcode()


# ========= PROJECT DIRS =========
ROOT     = Path(ANN_FILE.stem)
NORM_DIR = ROOT / "step1-normalized_input_data"
RNA_OUT  = ROOT / f"step2-rna_per_label_{LABEL_COL}"
ATAC_OUT = ROOT / f"step3-atac_per_label_{LABEL_COL}"

for d in (ROOT, NORM_DIR, RNA_OUT, ATAC_OUT):
    d.mkdir(parents=True, exist_ok=True)

# ========= HELPERS =========
def _strip_dash1(s: str) -> str:
    """Trim a trailing '-1' if present (common in cell barcodes)."""
    s = str(s).strip()
    return s[:-2] if s.endswith("-1") else s

# ========= NORMALIZERS =========
def norm_h5ad_barcode(b: str) -> str:
    """
    H5AD obs_names look like 'CELL_SAMPLE'.
    Keep as 'CELL_SAMPLE' (do NOT flip).
    Also trim '-1' on the CELL token if present.
    """
    s = str(b).strip()
    if "_" in s:
        cell, sample = s.split("_", 1)
    else:
        cell, sample = s, ""
    cell = _strip_dash1(cell)
    return f"{cell}_{sample}" if sample else cell

def norm_h5ad_barcode(b: str) -> str:
    """Normalize H5AD obs_names."""
    s = str(b).strip()
    if "_" in s:
        left, right = s.split("_", 1)
    else:
        left, right = s, ""
    left = _strip_dash1(left)
    right = _strip_dash1(right)

    if FLIP_BARCODE_ORDER_RNA:
        return f"{right}_{left}" if right else left
    else:
        return f"{left}_{right}" if right else left


def norm_ann_barcode(b: str) -> str:
    """Normalize annotation barcodes."""
    s = str(b).strip()
    if "_" in s:
        left, right = s.split("_", 1)
    else:
        left, right = s, ""
    left = _strip_dash1(left)
    right = _strip_dash1(right)

    if FLIP_BARCODE_ORDER_ANNOTATION:
        return f"{right}_{left}" if right else left
    else:
        return f"{left}_{right}" if right else left


def norm_frag_barcode(b: str) -> str:
    """Normalize fragment barcodes."""
    s = str(b).strip()
    if "_" in s:
        left, right = s.split("_", 1)
    else:
        left, right = s, ""
    left = _strip_dash1(left)
    right = _strip_dash1(right)

    if FLIP_BARCODE_ORDER_ATAC:
        return f"{right}_{left}" if right else left
    else:
        return f"{left}_{right}" if right else left


# def norm_frag_barcode(b: str) -> str:
#     """
#     Fragments already carry 'CELL_SAMPLE' with the IGVF sample token.
#     Leave them EXACTLY as-is to preserve the sample ID.
#     """
#     return str(b).strip()
