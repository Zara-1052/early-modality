#!/bin/bash
# histone_dmr_analysis/scripts/submit_scatter.sh
# Driver for Request #1: Histone marks vs DMRs (adult).
# Submits scatter data prep, DMR BED prep, then computeMatrix.
# The R scatter plot script (02) should be run after script 01 completes.
#
# Usage:
#   bash /expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis/scripts/submit_scatter.sh [--dry-run]

set -u

SCRIPT_DIR="/expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis/scripts"
LOG_DIR="/expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis/logs"

DRY_RUN=false
for arg in "$@"; do
    case "$arg" in
        --dry-run) DRY_RUN=true ;;
        *) echo "Unknown argument: $arg" >&2; exit 1 ;;
    esac
done

mkdir -p "$LOG_DIR"

echo "========================================="
echo "Request #1: Histone Marks vs DMRs (Adult)"
echo "========================================="
echo "Start: $(date)"
if $DRY_RUN; then echo "MODE: DRY RUN"; fi
echo ""

# Stage 0a: Prepare scatter data (DiffBind × DMR intersection)
CMD01="sbatch --parsable --output=${LOG_DIR}/01_scatter_prep_%j.out ${SCRIPT_DIR}/01_prepare_adult_scatter_data.sb"
echo "--- Stage 0a: Scatter data prep ---"
echo "  ${CMD01}"
if $DRY_RUN; then JID01="DRY_01"; else JID01=$(${CMD01}); fi
echo "  Job ID: ${JID01}"
echo ""

# Stage 0b: Prepare DMR BEDs for deepTools (parallel with 0a)
CMD03="sbatch --parsable --output=${LOG_DIR}/03_dmr_beds_%j.out ${SCRIPT_DIR}/03_prepare_adult_dmr_beds.sb"
echo "--- Stage 0b: DMR BED prep ---"
echo "  ${CMD03}"
if $DRY_RUN; then JID03="DRY_03"; else JID03=$(${CMD03}); fi
echo "  Job ID: ${JID03}"
echo ""

# Stage 1: computeMatrix (after DMR BED prep)
CMD04="sbatch --parsable --dependency=afterok:${JID03} --output=${LOG_DIR}/04_computematrix_%j.out ${SCRIPT_DIR}/04_computematrix_marks_at_dmrs.sb"
echo "--- Stage 1: computeMatrix (after Stage 0b) ---"
echo "  ${CMD04}"
if $DRY_RUN; then JID04="DRY_04"; else JID04=$(eval ${CMD04}); fi
echo "  Job ID: ${JID04}"
echo ""

echo "========================================="
echo "Pipeline submitted:"
echo "  01 scatter data prep:  ${JID01}"
echo "  03 DMR BED prep:       ${JID03}"
echo "  04 computeMatrix:      ${JID04} (after ${JID03})"
echo ""
echo "After job ${JID01} completes, run the R scatter plots:"
echo "  Rscript ${SCRIPT_DIR}/02_scatter_marks_vs_dmrs.R"
echo ""
if ! $DRY_RUN; then
    echo "Monitor: squeue -u ${USER} -j ${JID01},${JID03},${JID04}"
fi
echo "========================================="
