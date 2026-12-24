# Plan: Histone Marks vs DMRs + P12 HOMER Motif Analysis

## Context

Two requests from Jai for the BAP1 methylation paper:

1. **Histone marks vs DMRs (adult):** Log2 plots showing 5mC and 5hmC versus H2AK119ub, H3K27ac, and H3K27me3 at DMRs overall, gene bodies, and promoters. The existing adult pipeline has Section 14 (K119ub vs methylation scatter), but no equivalent for K27ac or K27me3, and no region-stratified versions. Need: (a) per-gene scatter plots of methylation fold vs histone DiffBind fold, and (b) deepTools metaprofile heatmaps of histone signals centered on DMR loci.

2. **P12 HOMER motif analysis:** The existing HOMER pipeline ran 13 comparisons on adult data (DMR directions, K119ub peaks, K27ac peaks). Jai wants the same on P12, specifically looking for NeuroD1/2 and Math1 motifs at hypomethylated DMRs. Plus: add K27me3 comparisons (which adult HOMER skipped).

All outputs go into a single new standalone directory for one-rsync syncing.

---

## Data Inventory

### Adult (Request #1 inputs)

| Data | Location | Format | Counts |
|------|----------|--------|--------|
| DMR gene body (mc) | `mariner_hi-c/biomodal/downstream/modality/DMR_processed/CG/genes/bed/mc_significant_*.bed` | modality BED 14-col | 7,522 hyper / 3,267 hypo |
| DMR gene body (hmc) | same dir, `hmc_significant_*.bed` | same | 1,967 hyper / 9,532 hypo |
| DMR promoter (mc) | `DMR_processed/CG/promoters/bed/mc_significant_*.bed` | same | 966 hyper / 726 hypo |
| DMR promoter (hmc) | same dir, `hmc_significant_*.bed` | same | 156 hyper / 274 hypo |
| DiffBind K119ub | `mariner_hi-c/peaks/diffbind/K119ub_diffbind_results_summit_appended_ap.txt` | 14-col TSV (Summit_Chr/Start/End, Fold, FDR) | ~26k peaks |
| DiffBind K27ac | same dir, `K27ac_diffbind_results_summit_appended_ap.txt` | same | ~16k peaks |
| DiffBind K27me3 | same dir, `K27me3_diffbind_results_summit_appended_ap.txt` | same | ~12k peaks |
| Histone BigWigs (adult) | `_shared_config.R` → local macOS paths at `sdsc/bigwigs/` | BigWig | K119ub, K27ac, K27me3 ctrl/mut |
| Methylation BigWigs (adult per-CpG) | `biomodal/evoC-run/exports/bigwig/merged_percpg/` | BigWig | CG mc/hmc ctrl/mut |

### P12 (Request #2 inputs)

| Data | Location | Counts |
|------|----------|--------|
| P12 DMR gene body (mc) | `early-modality/Results/gencode.vM25.mouse.genes.annotation/DMR_20261008_101358/DMR_mc_*.bed` | 5,084 sig (q<0.05) |
| P12 DMR gene body (hmc) | same dir, `DMR_hmc_*.bed` | 2,771 sig |
| P12 DMR promoter (mc) | `early-modality/Results/gencode.vM25.mouse.promoters.annotation/DMR_20261008_101604/DMR_mc_*.bed` | 240 sig |
| P12 DMR promoter (hmc) | same dir, `DMR_hmc_*.bed` | 6 sig |
| P12 K27me3 peaks | `mariner_hi-c/peaks/new/P12_H3K27me3_up.bed`, `P12_H3K27me3_down.bed` | ~1,500 / ~1,800 |
| P12 K27ac fullpeak | `early-modality/data/fullpeak/P12_H3K27ac_fullpeak_up.bed`, `_down.bed` | 1,703 up / 5,013 down |
| P12 K119ub BigWigs | `early-modality/hpc/outputs/k119ub/H2AK119ub_P12_ctrl.bw`, `_mut.bw` | merged group-mean |

### Known gaps

- **No P12 K119ub DiffBind** — only adult exists. P12 K119ub per-sample BigWigs exist (8 files) but no differential peak calling has been done. The B1-B4 (K119ub gained/lost) HOMER comparisons cannot run for P12.
- **No P12 K27ac DiffBind** — only fullpeak BEDs (up/down from SEACR/MACS2 condition-specific calls, not quantitative fold values). Usable for HOMER foreground/background but not for log2 scatter plots.

### Confirmed HPC paths

Adult histone BigWigs on Expanse at `/expanse/lustre/projects/csd940/zalibhai/sdsc/bigwigs/`:
- `H2AK119ubCtrl.bw`, `H2AK119ubMut.bw`
- `H3K27acCtrl.bw`, `H3K27acMut.bw`
- `H3K27me3Ctrl.bw`, `H3K27me3Mut.bw`

### "DMRs overall" = all modality annotations combined

Jai requests plots at "DMRs overall, gene bodies, and promoters." "Overall" means the full modality output across ALL 6 annotation types (genes, promoters, CpG islands, CpG shores, CpG shelves, TSS region), unioned. Adult significant DMR counts across annotations:

| Region | mC sig | hmC sig |
|--------|--------|---------|
| genes | 10,789 | 11,499 |
| promoters | 1,692 | 430 |
| cpg_islands | 442 | 172 |
| cpg_shores | 9,842 | 4,298 |
| cpg_shelves | 6,924 | 5,040 |
| tss_region | 192 | 31 |

The "overall" union will have overlapping coordinates across annotations (e.g., a gene body DMR and its CpG shore DMR at the same locus) — these get deduplicated by bedtools merge or handled as separate observations per annotation call.

---

## Output Directory

```
/expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis/
├── scripts/
│   ├── 01_prepare_adult_scatter_data.sb     # Join DiffBind + DMR → per-locus TSV
│   ├── 02_scatter_marks_vs_dmrs.R           # R scatter plots (log2FC × fold)
│   ├── 03_prepare_adult_dmr_beds.sb         # Format DMR BEDs for deepTools
│   ├── 04_computematrix_marks_at_dmrs.sb    # deepTools heatmaps
│   ├── 10_prepare_p12_homer_beds.sb         # P12 BED preparation
│   ├── 11_homer_single_run.sb               # HOMER runner (ported from mariner)
│   ├── 12_summarize_p12_homer.sb            # P12 HOMER results summary
│   ├── submit_scatter.sh                    # Driver: Request #1
│   └── submit_homer_p12.sh                  # Driver: Request #2
├── data/
│   ├── scatter/                             # Joined per-locus TSVs (intermediate)
│   └── beds/                                # Prepared BED files
├── results/
│   ├── scatter_plots/                       # 18 PNG/PDF scatter plots
│   ├── metaprofiles/                        # deepTools matrix + plotProfile outputs
│   └── homer_p12/                           # P12 HOMER comparison dirs
│       ├── beds/                            # Prepared P12 HOMER BEDs
│       ├── A1_p12_mc_hyper_vs_genome/
│       ├── ...
│       └── summary.txt
└── logs/
```

---

## Request #1: Histone Marks vs DMRs (Adult)

### Part A: Scatter Plots (log2FC × fold_change)

**Script: `01_prepare_adult_scatter_data.sb`** (SLURM, ~30 min, low resource)

For each of the 3 histone marks (K119ub, K27ac, K27me3):
1. Read DiffBind TSV → extract Summit_Chr:Summit_Start-Summit_End + Fold + FDR
2. Convert to BED3+2 (chr, start, end, fold, fdr)

For each of the 6 DMR annotation types (genes, promoters, cpg_islands, cpg_shores, cpg_shelves, tss_region) × 2 meth types (mc, hmc):
1. Read modality BED → extract chr, start, end, mod_fold_change, mod_difference, dmr_qvalue, Name
2. Add `chr` prefix (modality BEDs lack it)
3. Write annotation-specific BEDs for gene body and promoter
4. Create "overall" = union of ALL 6 annotation types, deduplicated by `bedtools merge` to collapse overlapping coordinates

Intersect: `bedtools intersect -a <DMR_BED> -b <DIFFBIND_BED> -wa -wb` to pair each DMR locus with overlapping DiffBind peaks. Output per-locus TSVs:
- `scatter_data_{mark}_{meth_type}_{region}.tsv` (18 files total: 3 marks × 2 meth types × 3 regions)
- Columns: dmr_chr, dmr_start, dmr_end, gene, meth_fold, meth_diff, meth_q, mark_fold, mark_fdr

Where multiple DiffBind peaks overlap one DMR, take the peak with the smallest FDR (most significant).

**Script: `02_scatter_marks_vs_dmrs.R`** (local R or HPC Rscript, ~2 min)

Reads the 18 TSVs, produces 18 scatter plots (3×2×3):
- x-axis: histone mark DiffBind Fold (log2)
- y-axis: methylation mod_fold_change (already log2 from modality) or mod_difference
- Color by DMR direction (hyper/hypo) or by significance
- Annotate: Pearson r, Spearman ρ, n_loci
- Facet layout option: 6 panels per figure (2 meth types × 3 regions), one figure per mark → 3 figures

Also produces:
- Combined 6×3 mega-panel (all 18 in one figure)
- Summary statistics TSV with correlation coefficients

### Part B: deepTools Metaprofile Heatmaps

**Script: `03_prepare_adult_dmr_beds.sb`** (SLURM, ~10 min)

Prepare DMR BEDs in chr-prefixed BED3 format, stratified by:
- Direction: hyper, hypo, all-significant
- Region: gene body, promoter, overall (union of all 6 annotation types, merged)
- Methylation type: mc, hmc

Reads from all 6 annotation dirs under `DMR_processed/CG/`: genes, promoters, cpg_islands, cpg_shores, cpg_shelves, tss_region.

Output: ~18 BED files in `data/beds/adult_dmr_*.bed` (3 regions × 2 meth × 3 directions)

**Script: `04_computematrix_marks_at_dmrs.sb`** (SLURM, ~2-4 hr, 32 CPUs / 128G)

For each DMR BED (hyper/hypo × mc/hmc × gene body/promoter):
- `computeMatrix reference-point --referencePoint center` with histone BigWigs
- `-b 10000 -a 10000 --binSize 50`
- BigWigs: K119ub ctrl/mut, K27ac ctrl/mut, K27me3 ctrl/mut (6 tracks)
- `plotProfile` and `plotHeatmap` for each

BigWig paths confirmed: `/expanse/lustre/projects/csd940/zalibhai/sdsc/bigwigs/` has all adult histone marks (K119ub, K27ac, K27me3 ctrl/mut). Methylation per-CpG BigWigs at `biomodal/evoC-run/exports/bigwig/merged_percpg/`.

Output: ~24 profile plots + 24 heatmaps in `results/metaprofiles/`

---

## Request #2: P12 HOMER Motif Analysis

### BED Preparation

**Script: `10_prepare_p12_homer_beds.sb`** (SLURM, ~15 min)

Mirrors `prepare_beds.sb` from the adult pipeline but uses P12 inputs:

| BED | Source | Processing |
|-----|--------|-----------|
| `mc_hyper_homer.bed` | P12 gene-body DMR mc, `mod_difference > 0 AND q < 0.05` | Add chr prefix, extract BED3 |
| `mc_hypo_homer.bed` | P12 gene-body DMR mc, `mod_difference < 0 AND q < 0.05` | Same |
| `hmc_hyper_homer.bed` | P12 gene-body DMR hmc, same filters | Same |
| `hmc_hypo_homer.bed` | P12 gene-body DMR hmc, same filters | Same |
| `coordinated_q4.bed` | P12 mc hyper ∩ hmc hypo at same gene | Join mc_hyper × hmc_hypo on gene Name |
| `discordant_q2.bed` | P12 mc hypo ∩ hmc hyper at same gene | Join mc_hypo × hmc_hyper on gene Name |
| `k27ac_gained.bed` | `P12_H3K27ac_fullpeak_up.bed` | Copy (already BED3 with chr) |
| `k27ac_lost.bed` | `P12_H3K27ac_fullpeak_down.bed` | Copy |
| `k27me3_gained.bed` | `P12_H3K27me3_up.bed` from `peaks/new/` | Copy |
| `k27me3_lost.bed` | `P12_H3K27me3_down.bed` from `peaks/new/` | Copy |

### HOMER Comparisons

**Script: `submit_homer_p12.sh`** (login node driver)

Submits BED prep → parallel HOMER jobs → summary, same 3-stage pattern as adult.

| ID | Foreground | Background | Name |
|----|-----------|-----------|------|
| A1 | mc_hyper_homer.bed | GENOME | p12_mc_hyper_vs_genome |
| A2 | mc_hypo_homer.bed | GENOME | p12_mc_hypo_vs_genome |
| A3 | hmc_hyper_homer.bed | GENOME | p12_hmc_hyper_vs_genome |
| A4 | hmc_hypo_homer.bed | GENOME | p12_hmc_hypo_vs_genome |
| A5 | coordinated_q4.bed | discordant_q2.bed | p12_coordinated_vs_discordant |
| C1 | k27ac_gained.bed | k27ac_lost.bed | p12_k27ac_gained_vs_lost |
| C2 | k27ac_lost.bed | k27ac_gained.bed | p12_k27ac_lost_vs_gained |
| C3 | k27ac_gained.bed | GENOME | p12_k27ac_gained_vs_genome |
| C4 | k27ac_lost.bed | GENOME | p12_k27ac_lost_vs_genome |
| D1 | k27me3_gained.bed | k27me3_lost.bed | p12_k27me3_gained_vs_lost |
| D2 | k27me3_lost.bed | k27me3_gained.bed | p12_k27me3_lost_vs_gained |
| D3 | k27me3_gained.bed | GENOME | p12_k27me3_gained_vs_genome |
| D4 | k27me3_lost.bed | GENOME | p12_k27me3_lost_vs_genome |

**Total: 13 HOMER comparisons** (4 DMR + 1 coordinated + 4 K27ac + 4 K27me3)

K119ub comparisons (B1-B4 from adult) are **skipped** — no P12 K119ub DiffBind exists.

**Script: `11_homer_single_run.sb`** — ported from `mariner_hi-c` version with updated paths pointing to the new output directory. Same HOMER parameters (`-size given -mask -p 8`, mm10 genome).

**Script: `12_summarize_p12_homer.sb`** — mirrors adult summarize script. The motifs-of-interest list adds the specific motifs Jai requested:
```
MOTIFS_OF_INTEREST=(
    "REST" "NRSF" "YY1" "SUZ12" "EZH2"
    "NeuroD" "MEF2" "CREB" "Brn2" "POU3F2"
    "FOXK1" "FOXK2" "ASXL"
    "CXXC" "IDAX" "TET"
    "Math1" "Atoh1" "Neurog" "bHLH"   # <-- NEW: Jai's specific motifs
)
```

The specific sequences Jai mentioned (5′CATATG for NeuroD1/2, 5′ACAGATGG for Math1) are E-box/bHLH family motifs that HOMER's known-motif database includes. The summary will flag whether these appear as enriched.

---

## Execution Order

### Request #1 (scatter + heatmaps)

```
Stage 0: 01_prepare_adult_scatter_data.sb + 03_prepare_adult_dmr_beds.sb  (parallel, no deps)
Stage 1: 02_scatter_marks_vs_dmrs.R  (after Stage 0 script 01)
Stage 2: 04_computematrix_marks_at_dmrs.sb  (after Stage 0 script 03)
```

### Request #2 (P12 HOMER)

```
Stage 0: 10_prepare_p12_homer_beds.sb
Stage 1: 11_homer_single_run.sb × 13  (parallel, after Stage 0)
Stage 2: 12_summarize_p12_homer.sb  (after all Stage 1)
```

Both request pipelines are independent and can run in parallel.

**Total SLURM jobs:** 2 (prep) + 1 (R scatter, could be local) + 1 (computeMatrix) + 1 (P12 BED prep) + 13 (P12 HOMER) + 1 (P12 summary) = 19 jobs

---

## Scripts to Write

| # | Script | Type | Lines (est.) | Conda env |
|---|--------|------|-------------|-----------|
| 1 | `01_prepare_adult_scatter_data.sb` | SLURM bash | ~120 | `mariner_env` (bedtools) |
| 2 | `02_scatter_marks_vs_dmrs.R` | R script | ~200 | system R 4.5.2 |
| 3 | `03_prepare_adult_dmr_beds.sb` | SLURM bash | ~80 | `mariner_env` (bedtools) |
| 4 | `04_computematrix_marks_at_dmrs.sb` | SLURM bash | ~150 | `calder2_env` (deepTools) |
| 5 | `10_prepare_p12_homer_beds.sb` | SLURM bash | ~130 | none (awk/cp) |
| 6 | `11_homer_single_run.sb` | SLURM bash | ~90 | `homer1` |
| 7 | `12_summarize_p12_homer.sb` | SLURM bash | ~100 | none (awk/grep) |
| 8 | `submit_scatter.sh` | login-node driver | ~60 | — |
| 9 | `submit_homer_p12.sh` | login-node driver | ~80 | — |

**Total: 9 scripts, ~1,010 lines**

---

## Verification

After running:

```bash
cd /expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis

# Request #1: scatter data exists
ls data/scatter/scatter_data_*.tsv  # expect 18 files
wc -l data/scatter/*.tsv            # each should have >100 loci

# Request #1: plots exist
ls results/scatter_plots/*.pdf      # expect 3 multi-panel PDFs + 1 mega-panel

# Request #1: metaprofiles
ls results/metaprofiles/*.png       # expect profile + heatmap per combination

# Request #2: P12 HOMER BEDs
ls results/homer_p12/beds/          # expect 10 BED files
wc -l results/homer_p12/beds/*.bed  # all non-empty

# Request #2: HOMER ran
ls results/homer_p12/*/knownResults.txt  # expect 13 files

# Request #2: specific motifs found
grep -i 'NeuroD\|Math1\|Atoh1\|CATATG' results/homer_p12/A2_*/knownResults.txt
# A2 = mc_hypo (hypomethylated) — where Jai expects NeuroD/Math1 enrichment

# Sync test
rsync -avPn /expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis/ local_dest/
```

