 ▐▛███▛█   Claude Code v2.1.357
▝▜██████▀  Opus 4.6 · Claude Ultra
 ▝▝   ▝▝   /expanse/lustre/projects/csd940/zalibhai

  ✉ You've got mail · a letter from the Claude Code team · /letter to open

❯ /effort max                                                                   
  ⎿  Set effort level to max (this session only): Maximum capability with
     deepest reasoning. May use excessive tokens resulting in long response
     times or overthinking. Use sparingly for the hardest tasks.

❯ please look at @mariner_hi-c/biomodal/downstream/scripts/homer/ and           
  @early-modality/hpc/scripts/ specifically for where i exported fullpeaks for  
  ubiquitination from modality - then read these messages and make a plan for a 
  new set of scripts using the different data inputs present in both repos      
  (mainly early-modality) in order to fulfill both these requests:              
                                                                                
  #1: Histone marks vs DMRs                                                     
                                                                                
  - @Jai Ramchandra (link): "do we have log2 plots for dmrs for 5mC and 5hmC    
  versus h2aub, h3k27ac, or h3k27me3"                                           
  - @Jai Ramchandra (link): "like not just gene bodies"                         
  - @Zara Alibhai (link): "H2aub yes it's in the most recent html I sent before 
  all the Astra stuff"                                                          
  - @Zara Alibhai (link): "Other marks no, I'd need to export them from         
  modality separately"                                                          
  - @Zara Alibhai (link): "I can do that tmrw for k27ac and k27me3, just need   
  to make sure I have the invariant beds"                                       
  - @Jai Ramchandra (link): "i think what we need to see is 1. 5mC vs h2aub, 2. 
  5hmC vs h2aub, 3. 5mC vs h3k27ac, 4. 5hmC vs h3k27ac, 5. 5mC vs h3k27me3, 6.  
  5hmC vs h3k27me3 at DMRs overall, gene bodies, and promoters"                 
  - @Jai Ramchandra (link): "im reading some papers and have a suspicion on     
  what some of these might look like….."                                        
  - @Zara Alibhai (link): "Yeah"                                                
                                                                                
  #2: Motif analysis                                                            
                                                                                
  - @Jai Ramchandra (link): "one more thing, i think we should do a motif       
  analysis for our DMRs for 5′CATATG and 5′ACAGATGG, which are motifs for       
  Neurod1/2, math1, and some others. some people have shown that                
  hypomethylation (5mC down, 5hmC up), is frequently occurring at this motif    
  during neuronal differentiation."                                             
  - @Zara Alibhai (link): "Ahhh I see yeah I think I did run Homer a while ago  
  but not specifically like that"                                               
  - @Zara Alibhai (link): "I'll see if it pops up tho!"                         
  - @Zara Alibhai (link): "I'm on my phone for the next hour still, if u wanna  
  look it up it's at https://github.com/Zaki-1052/mariner_hi-c/tree/main/biomod 
  al/downstream/results/homer_motif_enrichment"                                 
  - @Jai Ramchandra (link): "perf thanks!"                                      
  - @Jai Ramchandra (link): "is this adult or P12?"                             
  - @Zara Alibhai (link): "Adult"                                               
  - (TASK: do this on P12 now)                                                  
                                                                                
  The purpose is mainly to port over the existing scripts to use the additional 
  new data. Please make the outputs be in an easily syncable new folder so      
  that I don’t need to run multiple rsync’s with my 2FA code. Make sure to      
  start by exploring the existing scripts and data, and AskUserQuestion for any 
  decisions you’re unclear on                                                   
  ⎿  Listed directory mariner_hi-c/biomodal/downstream/scripts/homer/
  ⎿  Listed directory early-modality/hpc/scripts/

● Working

  I'll explore both repos to understand the existing pipeline structure, data
  inputs, and what needs to be ported.

  Read 4 files (ctrl+o to expand)
  ⎿  Loaded mariner_hi-c/biomodal/CLAUDE.md
  ⎿  Loaded mariner_hi-c/biomodal/downstream/CLAUDE.md
  ⎿  Loaded mariner_hi-c/biomodal/downstream/Methylation_Paper.md
  ⎿  Loaded mariner_hi-c/biomodal/downstream/TODOS.md
  ⎿  Loaded mariner_hi-c/biomodal/downstream/PLAN.md

● Good, I've read all 4 HOMER scripts. Now let me explore the early-modality
  repo to understand the data inputs, especially the fullpeak ubiquitination
  exports and what other marks are available.

  Read 4 files (ctrl+o to expand)
  ⎿  Loaded 1 skill from early-modality/.claude/skills
  ⎿  1 skill available

● Let me continue exploring the remaining scripts and existing data/results.

  Read 4 files (ctrl+o to expand)

● Now let me check the existing data: fullpeak BEDs, DiffBind results, BigWigs,
  and the mariner results for HOMER.

  Searched for 1 pattern, read 2 files, listed 14 directories · 1 failed (ctrl+o to expand)

● Let me check a few more data details before forming the plan.

  Read 2 files, listed 9 directories, ran 2 shell commands (ctrl+o to expand)

● Good — P12 has 5,084 significant mC DMRs and 2,771 significant hmC DMRs at
  gene bodies. Now I have a thorough picture. Let me ask the key questions
  before drafting the plan.

● Answered Claude's questions:
  ⎿  · For Request #1 (histone marks vs DMRs log2 plots): Jai wants 5mC/5hmC vs 
     H2Aub/H3K27ac/H3K27me3 at DMRs overall, gene bodies, and promoters. The 
     existing adult DiffBind files have all 3 marks. For P12, your DiffBind 
     files only cover K119ub and K27me3 (peaks/new/) — no P12 K27ac DiffBind 
     exists. The fullpeak BEDs cover K27ac and K27me3 for P12 but those are 
     ChIP-peak regions, not DiffBind fold-change values. Should this request be 
     for adult only, or do you also want P12 versions (which would be limited to
     K119ub and K27me3)? → Adult only (Recommended)
     · For the log2 plots — what tool/approach are you imagining? The existing 
     early-modality computeMatrix scripts use deepTools for metaprofile heatmaps
     (signal around regions). But 'log2 plots for DMRs' could mean: (a) scatter
     plots of methylation log2FC vs histone-mark log2FC per gene using DiffBind
     fold values, or (b) deepTools computeMatrix log2-ratio heatmaps (mC/hmC 
     bigwig signal centered on histone peaks), or (c) something else. Which 
     format matches what Jai wants? → Both
     · For Request #2 (motif analysis on P12): The existing HOMER pipeline ran 
     on adult DMRs (mc/hmc hyper/hypo) + adult K119ub + adult K27ac. For P12, 
     you have 5,084 sig mC DMRs and 2,771 sig hmC DMRs at gene bodies (from 
     early-modality Results). Should the P12 HOMER run mirror all 13 adult 
     comparisons (DMR directions + K119ub + K27ac vs genome/each other), or 
     focus specifically on the NeuroD1/2 / Math1 motifs Jai mentioned at P12 
     DMRs? → Full mirror + extras
     · Output location: you mentioned wanting everything in a single 
     easily-syncable folder. Should the new outputs go into early-modality/ 
     (where the fullpeak/computeMatrix work already lives), or into a new 
     top-level directory like /expanse/.../zalibhai/downstream_new/, or 
     somewhere else? → New standalone dir

● Good answers. Now I have everything I need to write the plan. Let me check one
  more thing about the P12 DMR promoter data to confirm region counts.

  Searched for 1 pattern, read 1 file, listed 1 directory (ctrl+o to expand)

● Confirmed: no P12 K119ub DiffBind exists. Now writing the plan.

● Updated plan
  ⎿  /plan to preview

● Answered Claude's questions:
  ⎿  · Adult histone BigWig paths on Expanse: _shared_config.R lists macOS-local
     paths (e.g. /Users/zakiralibhai/sdsc/bigwigs/H3K27me3Ctrl.bw). For the 
     deepTools computeMatrix heatmaps on SLURM, I need the HPC equivalents. Are 
     they at /expanse/lustre/projects/csd940/zalibhai/sdsc/bigwigs/ or 
     elsewhere? Or would you rather skip the computeMatrix step and generate 
     those heatmaps locally? → sdsc/bigwigs/ on Expanse
     · For 'DMRs overall': should that be the union of gene body + promoter, or 
     should it also include CpG island/shore/shelf DMR regions? Gene body + 
     promoter covers >90% of significant DMRs. → what are you talking about?? 
     we're running modality. i dont think there even is a way to restrict it to 
     certain annotations and even if there was why would we do that, we want all
     of the upstream data

● Got it — "overall" means the full modality output across all annotations, not
  a filtered subset. Let me verify the BigWig path and update the plan.

  Listed 1 directory, ran 1 shell command (ctrl+o to expand)

● Good — BigWigs confirmed at the expected HPC paths. Now updating the plan with
  the corrections.

● Updated plan
  ⎿  /plan to preview

● Now update the scatter data preparation to reflect using all annotation types
  for "overall":
● Updated plan
  ⎿  /plan to preview

● Now remove the open questions section since both are resolved:

● Updated plan
  ⎿  /plan to preview

● Also update the computeMatrix section and the prepare DMR beds script to
  reflect the confirmed paths:

● Updated plan
  ⎿  /plan to preview

● Update the DMR BED preparation to include all 6 annotation types:

● Updated plan
  ⎿  /plan to preview

● The plan is complete. All questions are resolved, all data sources confirmed,
  all gaps documented.

● Approved Claude's plan
  ⎿  Plan saved to: ~/.claude/plans/pasted-content-id-933b-please-typed-ocean-of
     -3eea2b4c-822b-4830-9010-2b030dcf394b.md · /plan to edit
     Plan: Histone Marks vs DMRs + P12 HOMER Motif Analysis

     Context

     Two requests from Jai for the BAP1 methylation paper:

     1. Histone marks vs DMRs (adult): Log2 plots showing 5mC and 5hmC versus
        H2AK119ub, H3K27ac, and H3K27me3 at DMRs overall, gene bodies, and
        promoters. The existing adult pipeline has Section 14 (K119ub vs
        methylation scatter), but no equivalent for K27ac or K27me3, and no
        region-stratified versions. Need: (a) per-gene scatter plots of
        methylation fold vs histone DiffBind fold, and (b) deepTools metaprofile
        heatmaps of histone signals centered on DMR loci.
     2. P12 HOMER motif analysis: The existing HOMER pipeline ran 13 comparisons
        on adult data (DMR directions, K119ub peaks, K27ac peaks). Jai wants
        the same on P12, specifically looking for NeuroD1/2 and Math1 motifs at
        hypomethylated DMRs. Plus: add K27me3 comparisons (which adult HOMER
        skipped).

     All outputs go into a single new standalone directory for one-rsync
     syncing.

     ---

     Data Inventory

     Adult (Request #1 inputs)

     Data: DMR gene body (mc)
     Location: mariner_hi-c/biomodal/downstream/modality/DMR_processed/CG/genes/
     bed/mc_significant_*.bed
     Format: modality BED 14-col
     Counts: 7,522 hyper / 3,267 hypo
     ────────────────────────────────────────
     Data: DMR gene body (hmc)
     Location: same dir, hmc_significant_*.bed
     Format: same
     Counts: 1,967 hyper / 9,532 hypo
     ────────────────────────────────────────
     Data: DMR promoter (mc)
     Location: DMR_processed/CG/promoters/bed/mc_significant_*.bed
     Format: same
     Counts: 966 hyper / 726 hypo
     ────────────────────────────────────────
     Data: DMR promoter (hmc)
     Location: same dir, hmc_significant_*.bed
     Format: same
     Counts: 156 hyper / 274 hypo
     ────────────────────────────────────────
     Data: DiffBind K119ub
     Location:
     mariner_hi-c/peaks/diffbind/K119ub_diffbind_results_summit_appended_ap.txt
     Format: 14-col TSV (Summit_Chr/Start/End, Fold, FDR)
     Counts: ~26k peaks
     ────────────────────────────────────────
     Data: DiffBind K27ac
     Location: same dir, K27ac_diffbind_results_summit_appended_ap.txt
     Format: same
     Counts: ~16k peaks
     ────────────────────────────────────────
     Data: DiffBind K27me3
     Location: same dir, K27me3_diffbind_results_summit_appended_ap.txt
     Format: same
     Counts: ~12k peaks
     ────────────────────────────────────────
     Data: Histone BigWigs (adult)
     Location: _shared_config.R → local macOS paths at sdsc/bigwigs/
     Format: BigWig
     Counts: K119ub, K27ac, K27me3 ctrl/mut
     ────────────────────────────────────────
     Data: Methylation BigWigs (adult per-CpG)
     Location: biomodal/evoC-run/exports/bigwig/merged_percpg/
     Format: BigWig
     Counts: CG mc/hmc ctrl/mut

     P12 (Request #2 inputs)

     ┌──────────┬─────────────────────────────────────────────┬────────────┐
     │   Data   │                  Location                   │   Counts   │
     ├──────────┼─────────────────────────────────────────────┼────────────┤
     │ P12 DMR  │ early-modality/Results/gencode.vM25.mouse.g │            │
     │ gene     │ enes.annotation/DMR_20261008_101358/DMR_mc_ │ 5,084 sig  │
     │ body     │ *.bed                                       │ (q<0.05)   │
     │ (mc)     │                                             │            │
     ├──────────┼─────────────────────────────────────────────┼────────────┤
     │ P12 DMR  │                                             │            │
     │ gene     │ same dir, DMR_hmc_*.bed                     │ 2,771 sig  │
     │ body     │                                             │            │
     │ (hmc)    │                                             │            │
     ├──────────┼─────────────────────────────────────────────┼────────────┤
     │ P12 DMR  │ early-modality/Results/gencode.vM25.mouse.p │            │
     │ promoter │ romoters.annotation/DMR_20261008_101604/DMR │ 240 sig    │
     │  (mc)    │ _mc_*.bed                                   │            │
     ├──────────┼─────────────────────────────────────────────┼────────────┤
     │ P12 DMR  │                                             │            │
     │ promoter │ same dir, DMR_hmc_*.bed                     │ 6 sig      │
     │  (hmc)   │                                             │            │
     ├──────────┼─────────────────────────────────────────────┼────────────┤
     │ P12      │ mariner_hi-c/peaks/new/P12_H3K27me3_up.bed, │ ~1,500 /   │
     │ K27me3   │  P12_H3K27me3_down.bed                      │ ~1,800     │
     │ peaks    │                                             │            │
     ├──────────┼─────────────────────────────────────────────┼────────────┤
     │ P12      │ early-modality/data/fullpeak/P12_H3K27ac_fu │ 1,703 up / │
     │ K27ac    │ llpeak_up.bed, _down.bed                    │  5,013     │
     │ fullpeak │                                             │ down       │
     ├──────────┼─────────────────────────────────────────────┼────────────┤
     │ P12      │ early-modality/hpc/outputs/k119ub/H2AK119ub │ merged     │
     │ K119ub   │ _P12_ctrl.bw, _mut.bw                       │ group-mean │
     │ BigWigs  │                                             │            │
     └──────────┴─────────────────────────────────────────────┴────────────┘

     Known gaps

     - No P12 K119ub DiffBind — only adult exists. P12 K119ub per-sample BigWigs
       exist (8 files) but no differential peak calling has been done. The
       B1-B4 (K119ub gained/lost) HOMER comparisons cannot run for P12.
     - No P12 K27ac DiffBind — only fullpeak BEDs (up/down from SEACR/MACS2
       condition-specific calls, not quantitative fold values). Usable for HOMER
       foreground/background but not for log2 scatter plots.

     Confirmed HPC paths

     Adult histone BigWigs on Expanse at
     /expanse/lustre/projects/csd940/zalibhai/sdsc/bigwigs/:
     - H2AK119ubCtrl.bw, H2AK119ubMut.bw
     - H3K27acCtrl.bw, H3K27acMut.bw
     - H3K27me3Ctrl.bw, H3K27me3Mut.bw

     "DMRs overall" = all modality annotations combined

     Jai requests plots at "DMRs overall, gene bodies, and promoters." "Overall"
     means the full modality output across ALL 6 annotation types (genes,
     promoters, CpG islands, CpG shores, CpG shelves, TSS region), unioned.
     Adult significant DMR counts across annotations:

     ┌─────────────┬────────┬─────────┐
     │   Region    │ mC sig │ hmC sig │
     ├─────────────┼────────┼─────────┤
     │ genes       │ 10,789 │ 11,499  │
     ├─────────────┼────────┼─────────┤
     │ promoters   │ 1,692  │ 430     │
     ├─────────────┼────────┼─────────┤
     │ cpg_islands │ 442    │ 172     │
     ├─────────────┼────────┼─────────┤
     │ cpg_shores  │ 9,842  │ 4,298   │
     ├─────────────┼────────┼─────────┤
     │ cpg_shelves │ 6,924  │ 5,040   │
     ├─────────────┼────────┼─────────┤
     │ tss_region  │ 192    │ 31      │
     └─────────────┴────────┴─────────┘

     The "overall" union will have overlapping coordinates across annotations
     (e.g., a gene body DMR and its CpG shore DMR at the same locus) — these get
     deduplicated by bedtools merge or handled as separate observations per
     annotation call.

     ---

     Output Directory

     /expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis/
     ├── scripts/
     │   ├── 01_prepare_adult_scatter_data.sb     # Join DiffBind + DMR → 
     per-locus TSV
     │   ├── 02_scatter_marks_vs_dmrs.R           # R scatter plots (log2FC × 
     fold)
     │   ├── 03_prepare_adult_dmr_beds.sb         # Format DMR BEDs for 
     deepTools
     │   ├── 04_computematrix_marks_at_dmrs.sb    # deepTools heatmaps
     │   ├── 10_prepare_p12_homer_beds.sb         # P12 BED preparation
     │   ├── 11_homer_single_run.sb               # HOMER runner (ported from 
     mariner)
     │   ├── 12_summarize_p12_homer.sb            # P12 HOMER results summary
     │   ├── submit_scatter.sh                    # Driver: Request #1
     │   └── submit_homer_p12.sh                  # Driver: Request #2
     ├── data/
     │   ├── scatter/                             # Joined per-locus TSVs 
     (intermediate)
     │   └── beds/                                # Prepared BED files
     ├── results/
     │   ├── scatter_plots/                       # 18 PNG/PDF scatter plots
     │   ├── metaprofiles/                        # deepTools matrix + 
     plotProfile outputs
     │   └── homer_p12/                           # P12 HOMER comparison dirs
     │       ├── beds/                            # Prepared P12 HOMER BEDs
     │       ├── A1_p12_mc_hyper_vs_genome/
     │       ├── ...
     │       └── summary.txt
     └── logs/

     ---

     Request #1: Histone Marks vs DMRs (Adult)

     Part A: Scatter Plots (log2FC × fold_change)

     Script: 01_prepare_adult_scatter_data.sb (SLURM, ~30 min, low resource)

     For each of the 3 histone marks (K119ub, K27ac, K27me3):
     1. Read DiffBind TSV → extract Summit_Chr:Summit_Start-Summit_End + Fold +
        FDR
     2. Convert to BED3+2 (chr, start, end, fold, fdr)

     For each of the 6 DMR annotation types (genes, promoters, cpg_islands,
     cpg_shores, cpg_shelves, tss_region) × 2 meth types (mc, hmc):
     1. Read modality BED → extract chr, start, end, mod_fold_change,
        mod_difference, dmr_qvalue, Name
     2. Add chr prefix (modality BEDs lack it)
     3. Write annotation-specific BEDs for gene body and promoter
     4. Create "overall" = union of ALL 6 annotation types, deduplicated by
        bedtools merge to collapse overlapping coordinates

     Intersect: bedtools intersect -a <DMR_BED> -b <DIFFBIND_BED> -wa -wb to
     pair each DMR locus with overlapping DiffBind peaks. Output per-locus TSVs:
     - scatter_data_{mark}_{meth_type}_{region}.tsv (18 files total: 3 marks × 2
       meth types × 3 regions)
     - Columns: dmr_chr, dmr_start, dmr_end, gene, meth_fold, meth_diff, meth_q,
       mark_fold, mark_fdr

     Where multiple DiffBind peaks overlap one DMR, take the peak with the
     smallest FDR (most significant).

     Script: 02_scatter_marks_vs_dmrs.R (local R or HPC Rscript, ~2 min)

     Reads the 18 TSVs, produces 18 scatter plots (3×2×3):
     - x-axis: histone mark DiffBind Fold (log2)
     - y-axis: methylation mod_fold_change (already log2 from modality) or
       mod_difference
     - Color by DMR direction (hyper/hypo) or by significance
     - Annotate: Pearson r, Spearman ρ, n_loci
     - Facet layout option: 6 panels per figure (2 meth types × 3 regions), one
       figure per mark → 3 figures

     Also produces:
     - Combined 6×3 mega-panel (all 18 in one figure)
     - Summary statistics TSV with correlation coefficients

     Part B: deepTools Metaprofile Heatmaps

     Script: 03_prepare_adult_dmr_beds.sb (SLURM, ~10 min)

     Prepare DMR BEDs in chr-prefixed BED3 format, stratified by:
     - Direction: hyper, hypo, all-significant
     - Region: gene body, promoter, overall (union of all 6 annotation types,
       merged)
     - Methylation type: mc, hmc

     Reads from all 6 annotation dirs under DMR_processed/CG/: genes, promoters,
     cpg_islands, cpg_shores, cpg_shelves, tss_region.

     Output: ~18 BED files in data/beds/adult_dmr_*.bed (3 regions × 2 meth × 3
     directions)

     Script: 04_computematrix_marks_at_dmrs.sb (SLURM, ~2-4 hr, 32 CPUs / 128G)

     For each DMR BED (hyper/hypo × mc/hmc × gene body/promoter):
     - computeMatrix reference-point --referencePoint center with histone
       BigWigs
     - -b 10000 -a 10000 --binSize 50
     - BigWigs: K119ub ctrl/mut, K27ac ctrl/mut, K27me3 ctrl/mut (6 tracks)
     - plotProfile and plotHeatmap for each

     BigWig paths confirmed:
     /expanse/lustre/projects/csd940/zalibhai/sdsc/bigwigs/ has all adult
     histone marks (K119ub, K27ac, K27me3 ctrl/mut). Methylation per-CpG BigWigs
     at biomodal/evoC-run/exports/bigwig/merged_percpg/.

     Output: ~24 profile plots + 24 heatmaps in results/metaprofiles/

     ---

     Request #2: P12 HOMER Motif Analysis

     BED Preparation

     Script: 10_prepare_p12_homer_beds.sb (SLURM, ~15 min)

     Mirrors prepare_beds.sb from the adult pipeline but uses P12 inputs:

     BED: mc_hyper_homer.bed
     Source: P12 gene-body DMR mc, mod_difference > 0 AND q < 0.05
     Processing: Add chr prefix, extract BED3
     ────────────────────────────────────────
     BED: mc_hypo_homer.bed
     Source: P12 gene-body DMR mc, mod_difference < 0 AND q < 0.05
     Processing: Same
     ────────────────────────────────────────
     BED: hmc_hyper_homer.bed
     Source: P12 gene-body DMR hmc, same filters
     Processing: Same
     ────────────────────────────────────────
     BED: hmc_hypo_homer.bed
     Source: P12 gene-body DMR hmc, same filters
     Processing: Same
     ────────────────────────────────────────
     BED: coordinated_q4.bed
     Source: P12 mc hyper ∩ hmc hypo at same gene
     Processing: Join mc_hyper × hmc_hypo on gene Name
     ────────────────────────────────────────
     BED: discordant_q2.bed
     Source: P12 mc hypo ∩ hmc hyper at same gene
     Processing: Join mc_hypo × hmc_hyper on gene Name
     ────────────────────────────────────────
     BED: k27ac_gained.bed
     Source: P12_H3K27ac_fullpeak_up.bed
     Processing: Copy (already BED3 with chr)
     ────────────────────────────────────────
     BED: k27ac_lost.bed
     Source: P12_H3K27ac_fullpeak_down.bed
     Processing: Copy
     ────────────────────────────────────────
     BED: k27me3_gained.bed
     Source: P12_H3K27me3_up.bed from peaks/new/
     Processing: Copy
     ────────────────────────────────────────
     BED: k27me3_lost.bed
     Source: P12_H3K27me3_down.bed from peaks/new/
     Processing: Copy

     HOMER Comparisons

     Script: submit_homer_p12.sh (login node driver)

     Submits BED prep → parallel HOMER jobs → summary, same 3-stage pattern as
     adult.

     ┌─────┬─────────────────────┬───────────────────┬─────────────────────┐
     │ ID  │     Foreground      │    Background     │        Name         │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ A1  │ mc_hyper_homer.bed  │ GENOME            │ p12_mc_hyper_vs_gen │
     │     │                     │                   │ ome                 │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ A2  │ mc_hypo_homer.bed   │ GENOME            │ p12_mc_hypo_vs_geno │
     │     │                     │                   │ me                  │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ A3  │ hmc_hyper_homer.bed │ GENOME            │ p12_hmc_hyper_vs_ge │
     │     │                     │                   │ nome                │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ A4  │ hmc_hypo_homer.bed  │ GENOME            │ p12_hmc_hypo_vs_gen │
     │     │                     │                   │ ome                 │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ A5  │ coordinated_q4.bed  │ discordant_q2.bed │ p12_coordinated_vs_ │
     │     │                     │                   │ discordant          │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ C1  │ k27ac_gained.bed    │ k27ac_lost.bed    │ p12_k27ac_gained_vs │
     │     │                     │                   │ _lost               │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ C2  │ k27ac_lost.bed      │ k27ac_gained.bed  │ p12_k27ac_lost_vs_g │
     │     │                     │                   │ ained               │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ C3  │ k27ac_gained.bed    │ GENOME            │ p12_k27ac_gained_vs │
     │     │                     │                   │ _genome             │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ C4  │ k27ac_lost.bed      │ GENOME            │ p12_k27ac_lost_vs_g │
     │     │                     │                   │ enome               │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ D1  │ k27me3_gained.bed   │ k27me3_lost.bed   │ p12_k27me3_gained_v │
     │     │                     │                   │ s_lost              │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ D2  │ k27me3_lost.bed     │ k27me3_gained.bed │ p12_k27me3_lost_vs_ │
     │     │                     │                   │ gained              │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ D3  │ k27me3_gained.bed   │ GENOME            │ p12_k27me3_gained_v │
     │     │                     │                   │ s_genome            │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ D4  │ k27me3_lost.bed     │ GENOME            │ p12_k27me3_lost_vs_ │
     │     │                     │                   │ genome              │
     └─────┴─────────────────────┴───────────────────┴─────────────────────┘

     Total: 13 HOMER comparisons (4 DMR + 1 coordinated + 4 K27ac + 4 K27me3)

     K119ub comparisons (B1-B4 from adult) are skipped — no P12 K119ub DiffBind
     exists.

     Script: 11_homer_single_run.sb — ported from mariner_hi-c version with
     updated paths pointing to the new output directory. Same HOMER parameters
     (-size given -mask -p 8, mm10 genome).

     Script: 12_summarize_p12_homer.sb — mirrors adult summarize script. The
     motifs-of-interest list adds the specific motifs Jai requested:
     MOTIFS_OF_INTEREST=(
         "REST" "NRSF" "YY1" "SUZ12" "EZH2"
         "NeuroD" "MEF2" "CREB" "Brn2" "POU3F2"
         "FOXK1" "FOXK2" "ASXL"
         "CXXC" "IDAX" "TET"
         "Math1" "Atoh1" "Neurog" "bHLH"   # <-- NEW: Jai's specific motifs
     )

     The specific sequences Jai mentioned (5′CATATG for NeuroD1/2, 5′ACAGATGG
     for Math1) are E-box/bHLH family motifs that HOMER's known-motif database
     includes. The summary will flag whether these appear as enriched.

     ---

     Execution Order

     Request #1 (scatter + heatmaps)

     Stage 0: 01_prepare_adult_scatter_data.sb + 03_prepare_adult_dmr_beds.sb  
     (parallel, no deps)
     Stage 1: 02_scatter_marks_vs_dmrs.R  (after Stage 0 script 01)
     Stage 2: 04_computematrix_marks_at_dmrs.sb  (after Stage 0 script 03)

     Request #2 (P12 HOMER)

     Stage 0: 10_prepare_p12_homer_beds.sb
     Stage 1: 11_homer_single_run.sb × 13  (parallel, after Stage 0)
     Stage 2: 12_summarize_p12_homer.sb  (after all Stage 1)

     Both request pipelines are independent and can run in parallel.

     Total SLURM jobs: 2 (prep) + 1 (R scatter, could be local) + 1
     (computeMatrix) + 1 (P12 BED prep) + 13 (P12 HOMER) + 1 (P12 summary) = 19
     jobs

     ---

     Scripts to Write

     ┌─────┬───────────────────────────┬────────────┬────────┬─────────────┐
     │  #  │          Script           │    Type    │ Lines  │  Conda env  │
     │     │                           │            │ (est.) │             │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │ 1   │ 01_prepare_adult_scatter_ │ SLURM bash │ ~120   │ mariner_env │
     │     │ data.sb                   │            │        │  (bedtools) │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │ 2   │ 02_scatter_marks_vs_dmrs. │ R script   │ ~200   │ system R    │
     │     │ R                         │            │        │ 4.5.2       │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │ 3   │ 03_prepare_adult_dmr_beds │ SLURM bash │ ~80    │ mariner_env │
     │     │ .sb                       │            │        │  (bedtools) │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │     │ 04_computematrix_marks_at │            │        │ calder2_env │
     │ 4   │ _dmrs.sb                  │ SLURM bash │ ~150   │             │
     │     │                           │            │        │ (deepTools) │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │ 5   │ 10_prepare_p12_homer_beds │ SLURM bash │ ~130   │ none        │
     │     │ .sb                       │            │        │ (awk/cp)    │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │ 6   │ 11_homer_single_run.sb    │ SLURM bash │ ~90    │ homer1      │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │ 7   │ 12_summarize_p12_homer.sb │ SLURM bash │ ~100   │ none        │
     │     │                           │            │        │ (awk/grep)  │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │ 8   │ submit_scatter.sh         │ login-node │ ~60    │ —           │
     │     │                           │  driver    │        │             │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │ 9   │ submit_homer_p12.sh       │ login-node │ ~80    │ —           │
     │     │                           │  driver    │        │             │
     └─────┴───────────────────────────┴────────────┴────────┴─────────────┘

     Total: 9 scripts, ~1,010 lines

     ---

     Verification

     After running:

     cd /expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis

     # Request #1: scatter data exists
     ls data/scatter/scatter_data_*.tsv  # expect 18 files
     wc -l data/scatter/*.tsv            # each should have >100 loci

     # Request #1: plots exist
     ls results/scatter_plots/*.pdf      # expect 3 multi-panel PDFs + 1 
     mega-panel

     # Request #1: metaprofiles
     ls results/metaprofiles/*.png       # expect profile + heatmap per 
     combination

     # Request #2: P12 HOMER BEDs
     ls results/homer_p12/beds/          # expect 10 BED files
     wc -l results/homer_p12/beds/*.bed  # all non-empty

     # Request #2: HOMER ran
     ls results/homer_p12/*/knownResults.txt  # expect 13 files

     # Request #2: specific motifs found
     grep -i 'NeuroD\|Math1\|Atoh1\|CATATG'
     results/homer_p12/A2_*/knownResults.txt
     # A2 = mc_hypo (hypomethylated) — where Jai expects NeuroD/Math1 enrichment

     # Sync test
     rsync -avPn /expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis/
     local_dest/

● Working

  Plan approved. Starting implementation — I'll create the directory structure
  and write all 9 scripts.

  Ran 1 shell command (ctrl+o to expand)

● Write(histone_dmr_analysis/scripts/01_prepare_adult_scatter_data.sb)
  ⎿  Wrote 157 lines to
     histone_dmr_analysis/scripts/01_prepare_adult_scatter_data.sb
       1 #!/bin/bash
       2 # histone_dmr_analysis/scripts/01_prepare_adult_scatter_data.sb
       3 #SBATCH --job-name=scatter_prep
       4 #SBATCH --output=/expanse/lustre/projects/csd940/zalibhai/histon
         e_dmr_analysis/logs/%x_%j.out
       5 #SBATCH --partition=shared
       6 #SBATCH --nodes=1
       7 #SBATCH --ntasks=1
       8 #SBATCH --cpus-per-task=4
       9 #SBATCH --mem=16G
     … +148 lines (ctrl+o to expand)

● Write(histone_dmr_analysis/scripts/02_scatter_marks_vs_dmrs.R)
  ⎿  Wrote 159 lines to
     histone_dmr_analysis/scripts/02_scatter_marks_vs_dmrs.R
       1 # histone_dmr_analysis/scripts/02_scatter_marks_vs_dmrs.R
       2 #
       3 # Scatter plots: histone mark DiffBind fold vs methylation fold 
         change
       4 # for 3 marks × 2 meth types × 3 regions = 18 combinations.
       5 #
       6 # Reads: data/scatter/scatter_data_{mark}_{meth}_{region}.tsv
       7 # Writes: results/scatter_plots/{mark}_scatter.pdf (3 multi-pane
         l figures)
       8 #         results/scatter_plots/all_scatter_mega.pdf (combined)
     … +151 lines (ctrl+o to expand)

● Write(histone_dmr_analysis/scripts/03_prepare_adult_dmr_beds.sb)
  ⎿  Wrote 104 lines to
     histone_dmr_analysis/scripts/03_prepare_adult_dmr_beds.sb
       1 #!/bin/bash
       2 # histone_dmr_analysis/scripts/03_prepare_adult_dmr_beds.sb
       3 #SBATCH --job-name=dmr_beds_prep
       4 #SBATCH --output=/expanse/lustre/projects/csd940/zalibhai/histon
         e_dmr_analysis/logs/%x_%j.out
       5 #SBATCH --partition=shared
       6 #SBATCH --nodes=1
       7 #SBATCH --ntasks=1
       8 #SBATCH --cpus-per-task=2
       9 #SBATCH --mem=8G
     … +95 lines (ctrl+o to expand)

● Write(histone_dmr_analysis/scripts/04_computematrix_marks_at_dmrs.sb)
  ⎿  Wrote 136 lines to
     histone_dmr_analysis/scripts/04_computematrix_marks_at_dmrs.sb
       1 #!/bin/bash
       2 # histone_dmr_analysis/scripts/04_computematrix_marks_at_dmrs.sb
       3 #SBATCH --job-name=cm_marks_dmrs
       4 #SBATCH --output=/expanse/lustre/projects/csd940/zalibhai/histon
         e_dmr_analysis/logs/%x_%j.out
       5 #SBATCH --partition=shared
       6 #SBATCH --nodes=1
       7 #SBATCH --ntasks=1
       8 #SBATCH --cpus-per-task=32
       9 #SBATCH --mem=128G
     … +127 lines (ctrl+o to expand)

● Now the P12 HOMER scripts:

● Write(histone_dmr_analysis/scripts/10_prepare_p12_homer_beds.sb)
  ⎿  Wrote 196 lines to
     histone_dmr_analysis/scripts/10_prepare_p12_homer_beds.sb
       1 #!/bin/bash
       2 # histone_dmr_analysis/scripts/10_prepare_p12_homer_beds.sb
       3 #SBATCH --job-name=p12_homer_beds
       4 #SBATCH --output=/expanse/lustre/projects/csd940/zalibhai/histon
         e_dmr_analysis/logs/%x_%j.out
       5 #SBATCH --partition=shared
       6 #SBATCH --nodes=1
       7 #SBATCH --ntasks=1
       8 #SBATCH --cpus-per-task=2
       9 #SBATCH --mem=8G
     … +187 lines (ctrl+o to expand)

● Write(histone_dmr_analysis/scripts/11_homer_single_run.sb)
  ⎿  Wrote 110 lines to histone_dmr_analysis/scripts/11_homer_single_run.sb
       1 #!/bin/bash
       2 # histone_dmr_analysis/scripts/11_homer_single_run.sb
       3 #SBATCH --job-name=homer_run
       4 #SBATCH --output=/expanse/lustre/projects/csd940/zalibhai/histon
         e_dmr_analysis/logs/homer_%j.out
       5 #SBATCH --partition=shared
       6 #SBATCH --nodes=1
       7 #SBATCH --ntasks=1
       8 #SBATCH --cpus-per-task=8
       9 #SBATCH --mem=32G
     … +101 lines (ctrl+o to expand)

● Write(histone_dmr_analysis/scripts/12_summarize_p12_homer.sb)
  ⎿  Wrote 126 lines to
     histone_dmr_analysis/scripts/12_summarize_p12_homer.sb
       1 #!/bin/bash
       2 # histone_dmr_analysis/scripts/12_summarize_p12_homer.sb
       3 #SBATCH --job-name=p12_homer_summary
       4 #SBATCH --output=/expanse/lustre/projects/csd940/zalibhai/histon
         e_dmr_analysis/logs/%x_%j.out
       5 #SBATCH --partition=shared
       6 #SBATCH --nodes=1
       7 #SBATCH --ntasks=1
       8 #SBATCH --cpus-per-task=1
       9 #SBATCH --mem=4G
     … +117 lines (ctrl+o to expand)

● Now the two driver scripts:

● Write(histone_dmr_analysis/scripts/submit_scatter.sh)
  ⎿  Wrote 68 lines to histone_dmr_analysis/scripts/submit_scatter.sh
       1 #!/bin/bash
       2 # histone_dmr_analysis/scripts/submit_scatter.sh
       3 # Driver for Request #1: Histone marks vs DMRs (adult).
       4 # Submits scatter data prep, DMR BED prep, then computeMatrix.
       5 # The R scatter plot script (02) should be run after script 01 c
         ompletes.
       6 #
       7 # Usage:
       8 #   bash /expanse/lustre/projects/csd940/zalibhai/histone_dmr_an
         alysis/scripts/submit_scatter.sh [--dry-run]
     … +60 lines (ctrl+o to expand)

● Write(histone_dmr_analysis/scripts/submit_homer_p12.sh)
  ⎿  Wrote 113 lines to histone_dmr_analysis/scripts/submit_homer_p12.sh
      1 #!/bin/bash
      2 # histone_dmr_analysis/scripts/submit_homer_p12.sh
      3 # Driver for Request #2: P12 HOMER motif enrichment.
      4 # Submits BED preparation, 13 parallel HOMER jobs, and a summary 
        job.
      5 #
      6 # Usage:
      7 #   bash /expanse/lustre/projects/csd940/zalibhai/histone_dmr_ana
        lysis/scripts/submit_homer_p12.sh [--dry-run]
      8 
     … +105 lines (ctrl+o to expand)

● All 9 scripts written. Let me verify the directory structure is complete and
  files are in place.

  Searched for 1 pattern (ctrl+o to expand)

● Chat

  All 9 scripts are written at
  /expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis/scripts/. Here's
  how to run them:

  Request #1 (histone marks vs DMRs):
  bash /expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis/scripts/sub
  mit_scatter.sh
  Then after job 01 completes:
  Rscript /expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis/scripts/
  02_scatter_marks_vs_dmrs.R 2>&1 | tee /expanse/lustre/projects/csd940/zalibhai
  /histone_dmr_analysis/logs/02_scatter.txt

  Request #2 (P12 HOMER):
  bash /expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis/scripts/sub
  mit_homer_p12.sh

  Both pipelines are independent and can run in parallel. Use --dry-run on
  either driver to preview job submissions without actually submitting.

  To sync everything locally:
  rsync -avP
  expanse:/expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis/
  ~/histone_dmr_analysis/
✻ Churned for 12m 3s · done Tuesday 11:28 PM

❯ /plan                                                                         
  ⎿  Current plan
     /home/zalibhai/.claude/plans/pasted-content-id-933b-please-typed-ocean-of-3
     eea2b4c-822b-4830-9010-2b030dcf394b.md

     Plan: Histone Marks vs DMRs + P12 HOMER Motif Analysis

     Context

     Two requests from Jai for the BAP1 methylation paper:

     1. Histone marks vs DMRs (adult): Log2 plots showing 5mC and 5hmC versus
        H2AK119ub, H3K27ac, and H3K27me3 at DMRs overall, gene bodies, and
        promoters. The existing adult pipeline has Section 14 (K119ub vs
        methylation scatter), but no equivalent for K27ac or K27me3, and no
        region-stratified versions. Need: (a) per-gene scatter plots of
        methylation fold vs histone DiffBind fold, and (b) deepTools metaprofile
        heatmaps of histone signals centered on DMR loci.
     2. P12 HOMER motif analysis: The existing HOMER pipeline ran 13 comparisons
        on adult data (DMR directions, K119ub peaks, K27ac peaks). Jai wants
        the same on P12, specifically looking for NeuroD1/2 and Math1 motifs at
        hypomethylated DMRs. Plus: add K27me3 comparisons (which adult HOMER
        skipped).

     All outputs go into a single new standalone directory for one-rsync
     syncing.

     ---

     Data Inventory

     Adult (Request #1 inputs)

     Data: DMR gene body (mc)
     Location: mariner_hi-c/biomodal/downstream/modality/DMR_processed/CG/genes/
     bed/mc_significant_*.bed
     Format: modality BED 14-col
     Counts: 7,522 hyper / 3,267 hypo
     ────────────────────────────────────────
     Data: DMR gene body (hmc)
     Location: same dir, hmc_significant_*.bed
     Format: same
     Counts: 1,967 hyper / 9,532 hypo
     ────────────────────────────────────────
     Data: DMR promoter (mc)
     Location: DMR_processed/CG/promoters/bed/mc_significant_*.bed
     Format: same
     Counts: 966 hyper / 726 hypo
     ────────────────────────────────────────
     Data: DMR promoter (hmc)
     Location: same dir, hmc_significant_*.bed
     Format: same
     Counts: 156 hyper / 274 hypo
     ────────────────────────────────────────
     Data: DiffBind K119ub
     Location:
     mariner_hi-c/peaks/diffbind/K119ub_diffbind_results_summit_appended_ap.txt
     Format: 14-col TSV (Summit_Chr/Start/End, Fold, FDR)
     Counts: ~26k peaks
     ────────────────────────────────────────
     Data: DiffBind K27ac
     Location: same dir, K27ac_diffbind_results_summit_appended_ap.txt
     Format: same
     Counts: ~16k peaks
     ────────────────────────────────────────
     Data: DiffBind K27me3
     Location: same dir, K27me3_diffbind_results_summit_appended_ap.txt
     Format: same
     Counts: ~12k peaks
     ────────────────────────────────────────
     Data: Histone BigWigs (adult)
     Location: _shared_config.R → local macOS paths at sdsc/bigwigs/
     Format: BigWig
     Counts: K119ub, K27ac, K27me3 ctrl/mut
     ────────────────────────────────────────
     Data: Methylation BigWigs (adult per-CpG)
     Location: biomodal/evoC-run/exports/bigwig/merged_percpg/
     Format: BigWig
     Counts: CG mc/hmc ctrl/mut

     P12 (Request #2 inputs)

     ┌──────────┬─────────────────────────────────────────────┬────────────┐
     │   Data   │                  Location                   │   Counts   │
     ├──────────┼─────────────────────────────────────────────┼────────────┤
     │ P12 DMR  │ early-modality/Results/gencode.vM25.mouse.g │            │
     │ gene     │ enes.annotation/DMR_20261008_101358/DMR_mc_ │ 5,084 sig  │
     │ body     │ *.bed                                       │ (q<0.05)   │
     │ (mc)     │                                             │            │
     ├──────────┼─────────────────────────────────────────────┼────────────┤
     │ P12 DMR  │                                             │            │
     │ gene     │ same dir, DMR_hmc_*.bed                     │ 2,771 sig  │
     │ body     │                                             │            │
     │ (hmc)    │                                             │            │
     ├──────────┼─────────────────────────────────────────────┼────────────┤
     │ P12 DMR  │ early-modality/Results/gencode.vM25.mouse.p │            │
     │ promoter │ romoters.annotation/DMR_20261008_101604/DMR │ 240 sig    │
     │  (mc)    │ _mc_*.bed                                   │            │
     ├──────────┼─────────────────────────────────────────────┼────────────┤
     │ P12 DMR  │                                             │            │
     │ promoter │ same dir, DMR_hmc_*.bed                     │ 6 sig      │
     │  (hmc)   │                                             │            │
     ├──────────┼─────────────────────────────────────────────┼────────────┤
     │ P12      │ mariner_hi-c/peaks/new/P12_H3K27me3_up.bed, │ ~1,500 /   │
     │ K27me3   │  P12_H3K27me3_down.bed                      │ ~1,800     │
     │ peaks    │                                             │            │
     ├──────────┼─────────────────────────────────────────────┼────────────┤
     │ P12      │ early-modality/data/fullpeak/P12_H3K27ac_fu │ 1,703 up / │
     │ K27ac    │ llpeak_up.bed, _down.bed                    │  5,013     │
     │ fullpeak │                                             │ down       │
     ├──────────┼─────────────────────────────────────────────┼────────────┤
     │ P12      │ early-modality/hpc/outputs/k119ub/H2AK119ub │ merged     │
     │ K119ub   │ _P12_ctrl.bw, _mut.bw                       │ group-mean │
     │ BigWigs  │                                             │            │
     └──────────┴─────────────────────────────────────────────┴────────────┘

     Known gaps

     - No P12 K119ub DiffBind — only adult exists. P12 K119ub per-sample BigWigs
       exist (8 files) but no differential peak calling has been done. The
       B1-B4 (K119ub gained/lost) HOMER comparisons cannot run for P12.
     - No P12 K27ac DiffBind — only fullpeak BEDs (up/down from SEACR/MACS2
       condition-specific calls, not quantitative fold values). Usable for HOMER
       foreground/background but not for log2 scatter plots.

     Confirmed HPC paths

     Adult histone BigWigs on Expanse at
     /expanse/lustre/projects/csd940/zalibhai/sdsc/bigwigs/:
     - H2AK119ubCtrl.bw, H2AK119ubMut.bw
     - H3K27acCtrl.bw, H3K27acMut.bw
     - H3K27me3Ctrl.bw, H3K27me3Mut.bw

     "DMRs overall" = all modality annotations combined

     Jai requests plots at "DMRs overall, gene bodies, and promoters." "Overall"
     means the full modality output across ALL 6 annotation types (genes,
     promoters, CpG islands, CpG shores, CpG shelves, TSS region), unioned.
     Adult significant DMR counts across annotations:

     ┌─────────────┬────────┬─────────┐
     │   Region    │ mC sig │ hmC sig │
     ├─────────────┼────────┼─────────┤
     │ genes       │ 10,789 │ 11,499  │
     ├─────────────┼────────┼─────────┤
     │ promoters   │ 1,692  │ 430     │
     ├─────────────┼────────┼─────────┤
     │ cpg_islands │ 442    │ 172     │
     ├─────────────┼────────┼─────────┤
     │ cpg_shores  │ 9,842  │ 4,298   │
     ├─────────────┼────────┼─────────┤
     │ cpg_shelves │ 6,924  │ 5,040   │
     ├─────────────┼────────┼─────────┤
     │ tss_region  │ 192    │ 31      │
     └─────────────┴────────┴─────────┘

     The "overall" union will have overlapping coordinates across annotations
     (e.g., a gene body DMR and its CpG shore DMR at the same locus) — these get
     deduplicated by bedtools merge or handled as separate observations per
     annotation call.

     ---

     Output Directory

     /expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis/
     ├── scripts/
     │   ├── 01_prepare_adult_scatter_data.sb     # Join DiffBind + DMR → 
     per-locus TSV
     │   ├── 02_scatter_marks_vs_dmrs.R           # R scatter plots (log2FC × 
     fold)
     │   ├── 03_prepare_adult_dmr_beds.sb         # Format DMR BEDs for 
     deepTools
     │   ├── 04_computematrix_marks_at_dmrs.sb    # deepTools heatmaps
     │   ├── 10_prepare_p12_homer_beds.sb         # P12 BED preparation
     │   ├── 11_homer_single_run.sb               # HOMER runner (ported from 
     mariner)
     │   ├── 12_summarize_p12_homer.sb            # P12 HOMER results summary
     │   ├── submit_scatter.sh                    # Driver: Request #1
     │   └── submit_homer_p12.sh                  # Driver: Request #2
     ├── data/
     │   ├── scatter/                             # Joined per-locus TSVs 
     (intermediate)
     │   └── beds/                                # Prepared BED files
     ├── results/
     │   ├── scatter_plots/                       # 18 PNG/PDF scatter plots
     │   ├── metaprofiles/                        # deepTools matrix + 
     plotProfile outputs
     │   └── homer_p12/                           # P12 HOMER comparison dirs
     │       ├── beds/                            # Prepared P12 HOMER BEDs
     │       ├── A1_p12_mc_hyper_vs_genome/
     │       ├── ...
     │       └── summary.txt
     └── logs/

     ---

     Request #1: Histone Marks vs DMRs (Adult)

     Part A: Scatter Plots (log2FC × fold_change)

     Script: 01_prepare_adult_scatter_data.sb (SLURM, ~30 min, low resource)

     For each of the 3 histone marks (K119ub, K27ac, K27me3):
     1. Read DiffBind TSV → extract Summit_Chr:Summit_Start-Summit_End + Fold +
        FDR
     2. Convert to BED3+2 (chr, start, end, fold, fdr)

     For each of the 6 DMR annotation types (genes, promoters, cpg_islands,
     cpg_shores, cpg_shelves, tss_region) × 2 meth types (mc, hmc):
     1. Read modality BED → extract chr, start, end, mod_fold_change,
        mod_difference, dmr_qvalue, Name
     2. Add chr prefix (modality BEDs lack it)
     3. Write annotation-specific BEDs for gene body and promoter
     4. Create "overall" = union of ALL 6 annotation types, deduplicated by
        bedtools merge to collapse overlapping coordinates

     Intersect: bedtools intersect -a <DMR_BED> -b <DIFFBIND_BED> -wa -wb to
     pair each DMR locus with overlapping DiffBind peaks. Output per-locus TSVs:
     - scatter_data_{mark}_{meth_type}_{region}.tsv (18 files total: 3 marks × 2
       meth types × 3 regions)
     - Columns: dmr_chr, dmr_start, dmr_end, gene, meth_fold, meth_diff, meth_q,
       mark_fold, mark_fdr

     Where multiple DiffBind peaks overlap one DMR, take the peak with the
     smallest FDR (most significant).

     Script: 02_scatter_marks_vs_dmrs.R (local R or HPC Rscript, ~2 min)

     Reads the 18 TSVs, produces 18 scatter plots (3×2×3):
     - x-axis: histone mark DiffBind Fold (log2)
     - y-axis: methylation mod_fold_change (already log2 from modality) or
       mod_difference
     - Color by DMR direction (hyper/hypo) or by significance
     - Annotate: Pearson r, Spearman ρ, n_loci
     - Facet layout option: 6 panels per figure (2 meth types × 3 regions), one
       figure per mark → 3 figures

     Also produces:
     - Combined 6×3 mega-panel (all 18 in one figure)
     - Summary statistics TSV with correlation coefficients

     Part B: deepTools Metaprofile Heatmaps

     Script: 03_prepare_adult_dmr_beds.sb (SLURM, ~10 min)

     Prepare DMR BEDs in chr-prefixed BED3 format, stratified by:
     - Direction: hyper, hypo, all-significant
     - Region: gene body, promoter, overall (union of all 6 annotation types,
       merged)
     - Methylation type: mc, hmc

     Reads from all 6 annotation dirs under DMR_processed/CG/: genes, promoters,
     cpg_islands, cpg_shores, cpg_shelves, tss_region.

     Output: ~18 BED files in data/beds/adult_dmr_*.bed (3 regions × 2 meth × 3
     directions)

     Script: 04_computematrix_marks_at_dmrs.sb (SLURM, ~2-4 hr, 32 CPUs / 128G)

     For each DMR BED (hyper/hypo × mc/hmc × gene body/promoter):
     - computeMatrix reference-point --referencePoint center with histone
       BigWigs
     - -b 10000 -a 10000 --binSize 50
     - BigWigs: K119ub ctrl/mut, K27ac ctrl/mut, K27me3 ctrl/mut (6 tracks)
     - plotProfile and plotHeatmap for each

     BigWig paths confirmed:
     /expanse/lustre/projects/csd940/zalibhai/sdsc/bigwigs/ has all adult
     histone marks (K119ub, K27ac, K27me3 ctrl/mut). Methylation per-CpG BigWigs
     at biomodal/evoC-run/exports/bigwig/merged_percpg/.

     Output: ~24 profile plots + 24 heatmaps in results/metaprofiles/

     ---

     Request #2: P12 HOMER Motif Analysis

     BED Preparation

     Script: 10_prepare_p12_homer_beds.sb (SLURM, ~15 min)

     Mirrors prepare_beds.sb from the adult pipeline but uses P12 inputs:

     BED: mc_hyper_homer.bed
     Source: P12 gene-body DMR mc, mod_difference > 0 AND q < 0.05
     Processing: Add chr prefix, extract BED3
     ────────────────────────────────────────
     BED: mc_hypo_homer.bed
     Source: P12 gene-body DMR mc, mod_difference < 0 AND q < 0.05
     Processing: Same
     ────────────────────────────────────────
     BED: hmc_hyper_homer.bed
     Source: P12 gene-body DMR hmc, same filters
     Processing: Same
     ────────────────────────────────────────
     BED: hmc_hypo_homer.bed
     Source: P12 gene-body DMR hmc, same filters
     Processing: Same
     ────────────────────────────────────────
     BED: coordinated_q4.bed
     Source: P12 mc hyper ∩ hmc hypo at same gene
     Processing: Join mc_hyper × hmc_hypo on gene Name
     ────────────────────────────────────────
     BED: discordant_q2.bed
     Source: P12 mc hypo ∩ hmc hyper at same gene
     Processing: Join mc_hypo × hmc_hyper on gene Name
     ────────────────────────────────────────
     BED: k27ac_gained.bed
     Source: P12_H3K27ac_fullpeak_up.bed
     Processing: Copy (already BED3 with chr)
     ────────────────────────────────────────
     BED: k27ac_lost.bed
     Source: P12_H3K27ac_fullpeak_down.bed
     Processing: Copy
     ────────────────────────────────────────
     BED: k27me3_gained.bed
     Source: P12_H3K27me3_up.bed from peaks/new/
     Processing: Copy
     ────────────────────────────────────────
     BED: k27me3_lost.bed
     Source: P12_H3K27me3_down.bed from peaks/new/
     Processing: Copy

     HOMER Comparisons

     Script: submit_homer_p12.sh (login node driver)

     Submits BED prep → parallel HOMER jobs → summary, same 3-stage pattern as
     adult.

     ┌─────┬─────────────────────┬───────────────────┬─────────────────────┐
     │ ID  │     Foreground      │    Background     │        Name         │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ A1  │ mc_hyper_homer.bed  │ GENOME            │ p12_mc_hyper_vs_gen │
     │     │                     │                   │ ome                 │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ A2  │ mc_hypo_homer.bed   │ GENOME            │ p12_mc_hypo_vs_geno │
     │     │                     │                   │ me                  │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ A3  │ hmc_hyper_homer.bed │ GENOME            │ p12_hmc_hyper_vs_ge │
     │     │                     │                   │ nome                │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ A4  │ hmc_hypo_homer.bed  │ GENOME            │ p12_hmc_hypo_vs_gen │
     │     │                     │                   │ ome                 │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ A5  │ coordinated_q4.bed  │ discordant_q2.bed │ p12_coordinated_vs_ │
     │     │                     │                   │ discordant          │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ C1  │ k27ac_gained.bed    │ k27ac_lost.bed    │ p12_k27ac_gained_vs │
     │     │                     │                   │ _lost               │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ C2  │ k27ac_lost.bed      │ k27ac_gained.bed  │ p12_k27ac_lost_vs_g │
     │     │                     │                   │ ained               │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ C3  │ k27ac_gained.bed    │ GENOME            │ p12_k27ac_gained_vs │
     │     │                     │                   │ _genome             │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ C4  │ k27ac_lost.bed      │ GENOME            │ p12_k27ac_lost_vs_g │
     │     │                     │                   │ enome               │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ D1  │ k27me3_gained.bed   │ k27me3_lost.bed   │ p12_k27me3_gained_v │
     │     │                     │                   │ s_lost              │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ D2  │ k27me3_lost.bed     │ k27me3_gained.bed │ p12_k27me3_lost_vs_ │
     │     │                     │                   │ gained              │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ D3  │ k27me3_gained.bed   │ GENOME            │ p12_k27me3_gained_v │
     │     │                     │                   │ s_genome            │
     ├─────┼─────────────────────┼───────────────────┼─────────────────────┤
     │ D4  │ k27me3_lost.bed     │ GENOME            │ p12_k27me3_lost_vs_ │
     │     │                     │                   │ genome              │
     └─────┴─────────────────────┴───────────────────┴─────────────────────┘

     Total: 13 HOMER comparisons (4 DMR + 1 coordinated + 4 K27ac + 4 K27me3)

     K119ub comparisons (B1-B4 from adult) are skipped — no P12 K119ub DiffBind
     exists.

     Script: 11_homer_single_run.sb — ported from mariner_hi-c version with
     updated paths pointing to the new output directory. Same HOMER parameters
     (-size given -mask -p 8, mm10 genome).

     Script: 12_summarize_p12_homer.sb — mirrors adult summarize script. The
     motifs-of-interest list adds the specific motifs Jai requested:
     MOTIFS_OF_INTEREST=(
         "REST" "NRSF" "YY1" "SUZ12" "EZH2"
         "NeuroD" "MEF2" "CREB" "Brn2" "POU3F2"
         "FOXK1" "FOXK2" "ASXL"
         "CXXC" "IDAX" "TET"
         "Math1" "Atoh1" "Neurog" "bHLH"   # <-- NEW: Jai's specific motifs
     )

     The specific sequences Jai mentioned (5′CATATG for NeuroD1/2, 5′ACAGATGG
     for Math1) are E-box/bHLH family motifs that HOMER's known-motif database
     includes. The summary will flag whether these appear as enriched.

     ---

     Execution Order

     Request #1 (scatter + heatmaps)

     Stage 0: 01_prepare_adult_scatter_data.sb + 03_prepare_adult_dmr_beds.sb  
     (parallel, no deps)
     Stage 1: 02_scatter_marks_vs_dmrs.R  (after Stage 0 script 01)
     Stage 2: 04_computematrix_marks_at_dmrs.sb  (after Stage 0 script 03)

     Request #2 (P12 HOMER)

     Stage 0: 10_prepare_p12_homer_beds.sb
     Stage 1: 11_homer_single_run.sb × 13  (parallel, after Stage 0)
     Stage 2: 12_summarize_p12_homer.sb  (after all Stage 1)

     Both request pipelines are independent and can run in parallel.

     Total SLURM jobs: 2 (prep) + 1 (R scatter, could be local) + 1
     (computeMatrix) + 1 (P12 BED prep) + 13 (P12 HOMER) + 1 (P12 summary) = 19
     jobs

     ---

     Scripts to Write

     ┌─────┬───────────────────────────┬────────────┬────────┬─────────────┐
     │  #  │          Script           │    Type    │ Lines  │  Conda env  │
     │     │                           │            │ (est.) │             │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │ 1   │ 01_prepare_adult_scatter_ │ SLURM bash │ ~120   │ mariner_env │
     │     │ data.sb                   │            │        │  (bedtools) │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │ 2   │ 02_scatter_marks_vs_dmrs. │ R script   │ ~200   │ system R    │
     │     │ R                         │            │        │ 4.5.2       │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │ 3   │ 03_prepare_adult_dmr_beds │ SLURM bash │ ~80    │ mariner_env │
     │     │ .sb                       │            │        │  (bedtools) │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │     │ 04_computematrix_marks_at │            │        │ calder2_env │
     │ 4   │ _dmrs.sb                  │ SLURM bash │ ~150   │             │
     │     │                           │            │        │ (deepTools) │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │ 5   │ 10_prepare_p12_homer_beds │ SLURM bash │ ~130   │ none        │
     │     │ .sb                       │            │        │ (awk/cp)    │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │ 6   │ 11_homer_single_run.sb    │ SLURM bash │ ~90    │ homer1      │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │ 7   │ 12_summarize_p12_homer.sb │ SLURM bash │ ~100   │ none        │
     │     │                           │            │        │ (awk/grep)  │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │ 8   │ submit_scatter.sh         │ login-node │ ~60    │ —           │
     │     │                           │  driver    │        │             │
     ├─────┼───────────────────────────┼────────────┼────────┼─────────────┤
     │ 9   │ submit_homer_p12.sh       │ login-node │ ~80    │ —           │
     │     │                           │  driver    │        │             │
     └─────┴───────────────────────────┴────────────┴────────┴─────────────┘

     Total: 9 scripts, ~1,010 lines

     ---

     Verification

     After running:

     cd /expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis

     # Request #1: scatter data exists
     ls data/scatter/scatter_data_*.tsv  # expect 18 files
     wc -l data/scatter/*.tsv            # each should have >100 loci

     # Request #1: plots exist
     ls results/scatter_plots/*.pdf      # expect 3 multi-panel PDFs + 1 
     mega-panel

     # Request #1: metaprofiles
     ls results/metaprofiles/*.png       # expect profile + heatmap per 
     combination

     # Request #2: P12 HOMER BEDs
     ls results/homer_p12/beds/          # expect 10 BED files
     wc -l results/homer_p12/beds/*.bed  # all non-empty

     # Request #2: HOMER ran
     ls results/homer_p12/*/knownResults.txt  # expect 13 files

     # Request #2: specific motifs found
     grep -i 'NeuroD\|Math1\|Atoh1\|CATATG'
     results/homer_p12/A2_*/knownResults.txt
     # A2 = mc_hypo (hypomethylated) — where Jai expects NeuroD/Math1 enrichment

     # Sync test
     rsync -avPn /expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis/
     local_dest/

     "/plan open" to edit this plan in Vim

❯ /plan open                                                                    
  ⎿  Opened plan in editor: /home/zalibhai/.claude/plans/pasted-content-id-933b-
     please-typed-ocean-of-3eea2b4c-822b-4830-9010-2b030dcf394b.md