# Antiviral Dose-Response Capstone

## Project Title
**Integrating Experimental and Computational Methods for Antiviral Dose-Response Analysis**

## Overview
This capstone project investigates how computational tools can make antiviral dose-response analysis more reproducible, rigorous, and accessible in academic biomedical research.

The project builds on hands-on summer research experience in molecular virology involving Herpes Simplex Virus type 1 (HSV-1), cellular viability assays, viral growth assays, and quantitative analysis of antiviral and cytotoxicity responses. That experimental experience motivated a broader methodological question: how can researchers move from raw experimental measurements to reliable and interpretable dose-response results in a transparent and reproducible way?

The capstone will combine biological research, statistical modeling, and software development to create and evaluate a reproducible workflow for antiviral dose-response analysis.

## Current Research Question
How can a reproducible computational workflow improve the analysis, interpretation, and accessibility of antiviral dose-response data in academic research settings?

This question may be refined as the literature review and methods-development process continue.

## Project Goals
The project aims to:

- examine current methods used to analyze antiviral dose-response experiments
- connect experimental design and biological interpretation with computational analysis
- develop a standardized workflow for processing dose-response data
- perform nonlinear regression and estimate parameters such as IC50 and CC50
- evaluate model quality and identify unreliable curve fits
- generate clear and reproducible visualizations
- create an analysis protocol that can be used by biomedical researchers
- develop an accessible computational implementation, potentially including an interactive interface
- validate the workflow using synthetic and publicly available data

## Scientific Context
Antiviral screening often involves measuring how cells or viruses respond to increasing concentrations of a candidate compound. These experiments can be used to estimate quantities such as:

- **IC50**: the concentration associated with 50% inhibition of a measured response
- **CC50**: the concentration associated with 50% reduction in cell viability
- **Selectivity-related measures**: comparisons between antiviral activity and cytotoxicity

This project is particularly informed by research on HSV-1 and G-quadruplex-targeting compounds. The biological context provides a real-world use case for evaluating how experimental measurements are converted into quantitative conclusions.

## Planned Deliverables
The current planned deliverables include:

1. **Scientific analysis protocol**  
   A documented workflow for processing, modeling, evaluating, and interpreting antiviral dose-response data.

2. **Interactive research interface**  
   A user-facing interface that may allow researchers to upload dose-response data, visualize fitted curves, inspect model diagnostics, and export results.

3. **Technical capstone report**  
   Documentation of the biological motivation, literature review, methods, analysis, validation, limitations, and conclusions.

## Repository Structure

```text
antiviral-dose-response-capstone/
│
├── README.md
├── docs/
│   ── project-overview.md
└── .gitignore

