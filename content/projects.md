---
title: "Research Projects"
layout: "resumate-doc"
url: "/projects/"
summary: "Current and Past Research Projects"
---

## Current Projects

### TELOS - Target-trial Emulation & Learning-Oriented System

**Duration:** 2025  
**Role:** Team Lead  
**Recognition:** Grand Prize, Korea Clinical Datathon 2025

**Description:**  
TELOS is a target-trial emulation workflow for mapping registered clinical-trial protocols to observational cohorts, statistical analysis, and reproducible reporting. Built for KCD2025 on MIMIC-IV, it connects clinical trial design, cohort construction, analysis, and evidence generation.

**Key Achievements:**
- Won the Grand Prize at KCD2025
- Designed the workflow for trial protocol extraction, cohort selection from MIMIC-IV, statistical analysis, and automated reporting
- Demonstrated trial emulation for steroid treatment in severe septic shock
- Identified high-acuity data limitations and scalability paths to other diseases

**Technologies:** Python, MIMIC-IV, target-trial emulation, statistical analysis, clinical reporting

---

### Iterative Target Trial Emulation Using Real-World Medical Data

**Duration:** 2026  
**Role:** Team3  
**Recognition:** Excellence Award, President of the Korea Institute of Science and Technology Award, 2026 AI Co-Scientist Challenge Korea

**Description:**  
This project develops an OMOP-CDM-compatible workflow for target-trial emulation using real-world medical data. The workflow decomposes trial emulation into cohort extraction, causal inference, propensity score matching, and clinical report generation.

**Key Achievements:**
- Placed 4th overall at the 2026 AI Co-Scientist Challenge Korea
- Built OMOP-CDM-compatible workflows for potential deployment across Korean university hospitals
- Reproduced trends from PLATO, LEADER, and ARISTOTLE using Synthea-based synthetic data
- Conducted the work through collaboration among BiLab, PILL, and Pathfinder Lab

**Technologies:** Python, OMOP-CDM, causal inference, propensity score matching, clinical report generation

---

### mimic-iv-omop-pg

**Duration:** 2026  
**Role:** Open-source developer

**Description:**  
mimic-iv-omop-pg is a PostgreSQL port of the OHDSI/MIMIC ETL. It lets MIMIC-IV run on an existing OHDSI Broadsea stack with Postgres, WebAPI, and ATLAS, without a separate BigQuery project.

**Key Achievements:**
- Ported 39 BigQuery SQL files to PostgreSQL
- Converted 92% automatically and patched edge cases manually
- Verified 24/24 OHDSI unit tests, 38/38 view creation, and integrity checks
- Documented limitations around row identity, MIMIC-IV version support, OMOP CDM version, and waveform modules

**Technologies:** PostgreSQL, OHDSI, OMOP CDM, MIMIC-IV, Broadsea, SQL

---

### LangGraph-based CT Metal Artifact Reduction

**Duration:** Dec 2024 – Present  
**Role:** Researcher, Seoul National University BiLab  
**Advisors:** Prof. Kyungsang Kim (Harvard Medical School, Massachusetts General Hospital), Prof. Dongheon Lee

**Description:**  
This project studies adaptive CT metal artifact reduction workflows for robust medical image restoration under varying artifact severity, material, size, and location.

**Key Objectives:**
- Adapt metal thresholds to variations in artifact severity across materials, sizes, and locations
- Improve structural restoration compared with representative MAR baselines
- Support robust artifact mitigation across body and head CT protocols

**Technologies:** Python, PyTorch, Medical Imaging (DICOM), CT Image Processing

---

## Past Projects

### CT Metal Artifact Reduction for AAPM Grand Challenge

**Duration:** Dec 2023 – Dec 2024  
**Role:** Visiting Researcher  
**Institution:** Chungnam University Medical Engineering Laboratory  
**Supervisor:** Prof. Kyungsang Kim, Prof. Dongheon Lee

**Description:**  
Developed a CT metal artifact reduction and enhancement model specifically for the AAPM Grand Challenge competition. The project focused on creating robust algorithms that can handle various types of metal artifacts in CT scans.

**Key Achievements:**
- Ranked 21st overall in the AAPM Grand Challenge
- Developed CT metal artifact reduction and enhancement model
- Evaluated restoration behavior across diverse artifact patterns
- Successfully handled diverse artifact patterns in clinical CT images

**Technologies:** Python, PyTorch, Medical Imaging, CT Reconstruction, Deep Learning

---

### Left Ventricular Mass Quantification using Meta-Learning

**Duration:** May 2022 – Nov 2022  
**Role:** Team Leader  
**Program:** Medical AI Expert Training, Korea Human Resource Development Institute for Health & Welfare  
**Advisor:** Prof. Dongheon Lee (Chungnam National University)

**Description:**  
Led a collaborative project with professors and doctors to develop a MAML-based segmentation model for accurate left ventricular mass quantification from multi-view echocardiograms in few-shot settings. This research addresses the challenge of limited labeled medical imaging data.

**Key Achievements:**
- Published in PeerJ Computer Science (2025)
- Successfully applied meta-learning to medical image segmentation
- Achieved accurate quantification with minimal training samples
- Collaborated with medical professionals to define research objectives

**Technologies:** Model-Agnostic Meta-Learning (MAML), PyTorch, Echocardiography, Few-shot Learning

[[Publication]](https://scholar.google.co.kr/citations?view_op=view_citation&hl=ko&user=cLAlajcAAAAJ&citation_for_view=cLAlajcAAAAJ:W7OEmFMy1HYC)

---

### Computer Vision Research

**Duration:** March 2018 – Aug 2020  
**Role:** Graduate Researcher  
**Lab:** Intelligent Technology Lab, Inha University  
**PI:** Phillkyu Rhee

**Description:**  
Conducted comprehensive research in computer vision, focusing on hierarchical learning, object detection, and active learning methods. The project resulted in multiple publications in peer-reviewed journals.

**Key Achievements:**
- 6 research papers published in computer vision field (1 as first author)
- Designed hierarchical feature model for learning new classes using sampling
- Implemented multi-object detection model using hierarchical knowledge transfer
- Developed EER-ASSL (Expected Error Reduction Active Semi-Supervised Learning) framework
- Enabled adaptation to new object classes and unseen distributions

**Research Areas:**
- Hierarchical feature learning
- Open-set object detection
- Active semi-supervised learning
- Knowledge transfer and adaptation

**Technologies:** Python, TensorFlow, OpenCV, Computer Vision, Deep Learning

The papers from this lab are listed on the [publications](/publications/) page.

---

## Research Collaborations

I actively collaborate with researchers from:
- **Harvard Medical School / Massachusetts General Hospital** - Medical Imaging Lab
- **Chungnam National University** - Biomedical Engineering Research Institute
- **Inha University** - Intelligent Technology Lab

---

*Research interests and contact details are on the [about](/about/) page.*
