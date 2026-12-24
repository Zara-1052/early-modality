# histone_dmr_analysis/scripts/02_scatter_marks_vs_dmrs.R
#
# Scatter plots: histone mark DiffBind fold vs methylation fold change
# for 3 marks × 2 meth types × 3 regions = 18 combinations.
#
# Reads: data/scatter/scatter_data_{mark}_{meth}_{region}.tsv
# Writes: results/scatter_plots/{mark}_scatter.pdf (3 multi-panel figures)
#         results/scatter_plots/all_scatter_mega.pdf (combined)
#         results/scatter_plots/scatter_summary.tsv (correlation stats)
#
# Usage: Rscript scripts/02_scatter_marks_vs_dmrs.R

library(ggplot2)
library(patchwork)

BASE_DIR <- "/expanse/lustre/projects/csd940/zalibhai/histone_dmr_analysis"
DATA_DIR <- file.path(BASE_DIR, "data", "scatter")
OUT_DIR  <- file.path(BASE_DIR, "results", "scatter_plots")
dir.create(OUT_DIR, recursive = TRUE, showWarnings = FALSE)

MARKS   <- c("K119ub", "K27ac", "K27me3")
METHS   <- c("mc", "hmc")
REGIONS <- c("overall", "genes", "promoters")

MARK_LABELS <- c(K119ub = "H2AK119ub", K27ac = "H3K27ac", K27me3 = "H3K27me3")
METH_LABELS <- c(mc = "5mC", hmc = "5hmC")
REGION_LABELS <- c(overall = "DMRs Overall", genes = "Gene Bodies", promoters = "Promoters")

METH_COLORS <- c(mc = "#E41A1C", hmc = "#377EB8")
DIR_COLORS  <- c(hyper = "#E41A1C", hypo = "#377EB8")

theme_scatter <- function(base_size = 9) {
    theme_bw(base_size = base_size) +
    theme(
        panel.grid.minor = element_blank(),
        strip.background = element_rect(fill = "grey95"),
        plot.title = element_text(size = base_size + 1, face = "bold"),
        axis.title = element_text(size = base_size)
    )
}

summary_rows <- list()

make_scatter <- function(mark, meth, region) {
    fname <- file.path(DATA_DIR, sprintf("scatter_data_%s_%s_%s.tsv", mark, meth, region))

    if (!file.exists(fname)) {
        return(NULL)
    }

    dat <- read.delim(fname, stringsAsFactors = FALSE)

    if (nrow(dat) < 10) {
        return(NULL)
    }

    dat$direction <- ifelse(dat$meth_diff > 0, "hyper", "hypo")
    dat$mark_log2 <- dat$mark_fold

    r_pearson  <- cor(dat$mark_log2, dat$meth_diff, use = "complete.obs", method = "pearson")
    r_spearman <- cor(dat$mark_log2, dat$meth_diff, use = "complete.obs", method = "spearman")
    n_loci     <- nrow(dat)

    summary_rows[[length(summary_rows) + 1]] <<- data.frame(
        mark = mark, meth = meth, region = region,
        n_loci = n_loci,
        pearson_r = round(r_pearson, 4),
        spearman_rho = round(r_spearman, 4),
        stringsAsFactors = FALSE
    )

    label_text <- sprintf("n=%d\nr=%.3f\nρ=%.3f", n_loci, r_pearson, r_spearman)

    p <- ggplot(dat, aes(x = mark_log2, y = meth_diff, color = direction)) +
        geom_point(size = 0.4, alpha = 0.3) +
        geom_hline(yintercept = 0, linetype = "dashed", color = "grey50", linewidth = 0.3) +
        geom_vline(xintercept = 0, linetype = "dashed", color = "grey50", linewidth = 0.3) +
        geom_smooth(method = "lm", se = TRUE, color = "black", linewidth = 0.5, linetype = "solid") +
        scale_color_manual(values = DIR_COLORS, guide = "none") +
        annotate("text", x = Inf, y = Inf, label = label_text,
                 hjust = 1.1, vjust = 1.1, size = 2.5, color = "grey30") +
        labs(
            title = REGION_LABELS[region],
            x = sprintf("%s log2(Fold)", MARK_LABELS[mark]),
            y = sprintf("%s difference (mut - ctrl)", METH_LABELS[meth])
        ) +
        theme_scatter()

    p
}

for (mark in MARKS) {
    plots <- list()
    idx <- 1

    for (meth in METHS) {
        for (region in REGIONS) {
            p <- make_scatter(mark, meth, region)
            if (!is.null(p)) {
                plots[[idx]] <- p
                idx <- idx + 1
            }
        }
    }

    if (length(plots) > 0) {
        combined <- wrap_plots(plots, ncol = 3) +
            plot_annotation(
                title = sprintf("%s vs Methylation at DMRs", MARK_LABELS[mark]),
                theme = theme(plot.title = element_text(size = 14, face = "bold"))
            )

        outfile <- file.path(OUT_DIR, sprintf("%s_scatter.pdf", mark))
        ggsave(outfile, combined, width = 12, height = 8, dpi = 300)
        ggsave(sub("\\.pdf$", ".png", outfile), combined, width = 12, height = 8, dpi = 300)
        cat(sprintf("Saved: %s\n", outfile))
    }
}

all_plots <- list()
idx <- 1
for (mark in MARKS) {
    for (meth in METHS) {
        for (region in REGIONS) {
            p <- make_scatter(mark, meth, region)
            if (!is.null(p)) {
                all_plots[[idx]] <- p
                idx <- idx + 1
            }
        }
    }
}

if (length(all_plots) > 0) {
    mega <- wrap_plots(all_plots, ncol = 3) +
        plot_annotation(
            title = "Histone Marks vs Methylation at DMRs (Adult)",
            subtitle = "Rows: K119ub/K27ac/K27me3 × 5mC/5hmC | Cols: Overall/Gene Bodies/Promoters",
            theme = theme(
                plot.title = element_text(size = 14, face = "bold"),
                plot.subtitle = element_text(size = 10, color = "grey40")
            )
        )

    outfile <- file.path(OUT_DIR, "all_scatter_mega.pdf")
    ggsave(outfile, mega, width = 14, height = 20, dpi = 300)
    ggsave(sub("\\.pdf$", ".png", outfile), mega, width = 14, height = 20, dpi = 300)
    cat(sprintf("Saved: %s\n", outfile))
}

if (length(summary_rows) > 0) {
    summary_df <- do.call(rbind, summary_rows)
    summary_file <- file.path(OUT_DIR, "scatter_summary.tsv")
    write.table(summary_df, summary_file, sep = "\t", row.names = FALSE, quote = FALSE)
    cat(sprintf("\nSummary statistics saved: %s\n", summary_file))
    print(summary_df)
}

cat("\nDone.\n")
