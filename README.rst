Anomaly Detection Learning Resources
====================================

.. image:: https://img.shields.io/github/stars/yzhao062/anomaly-detection-resources.svg
   :target: https://github.com/yzhao062/anomaly-detection-resources
   :alt: GitHub stars


.. image:: https://img.shields.io/github/forks/yzhao062/anomaly-detection-resources.svg?color=blue
   :target: https://github.com/yzhao062/anomaly-detection-resources/network
   :alt: GitHub forks


.. image:: https://img.shields.io/github/license/yzhao062/anomaly-detection-resources.svg?color=blue
   :target: https://github.com/yzhao062/anomaly-detection-resources/blob/master/LICENSE
   :alt: License


.. image:: https://awesome.re/badge-flat2.svg
   :target: https://awesome.re/badge-flat2.svg
   :alt: Awesome


.. image:: https://img.shields.io/badge/ADBench-benchmark_results-pink
   :target: https://github.com/Minqi824/ADBench
   :alt: Benchmark


----

`Outlier Detection <https://en.wikipedia.org/wiki/Anomaly_detection>`_
(also known as *Anomaly Detection*) is an exciting yet challenging field,
which aims to identify outlying objects that are deviant from the general data distribution.
Outlier detection has been proven critical in many fields, such as credit card
fraud analytics, network intrusion detection, and mechanical unit defect detection.

**This repository collects**:


#. LLM and Agent Work on Anomaly Detection
#. Books & Academic Papers
#. Online Courses and Videos
#. Outlier Datasets
#. Open-source and Commercial Libraries/Toolkits
#. Key Conferences & Journals


**More items will be added to the repository**.
Please feel free to suggest other key resources by opening an issue report,
submitting a pull request, or dropping me an email @ (yzhao010@usc.edu).
Enjoy reading!

You may also find my `[GitHub] <https://github.com/yzhao062>`_, `[USC FORTIS Lab] <https://github.com/USC-FORTIS>`_, and
`[Google Scholar] <https://scholar.google.com/citations?user=zoGDYsoAAAAJ&hl=en>`_ relevant,
especially `PyOD 3 <https://github.com/yzhao062/pyod>`_, `AD-AGENT <https://github.com/USC-FORTIS/AD-AGENT>`_, `ADBench <https://github.com/Minqi824/ADBench>`_, and `NLP-ADBench <https://github.com/USC-FORTIS/NLP-ADBench>`_.

**Last refresh**: December 2026.

----

Table of Contents
-----------------

* `1. LLMs and Agents for Anomaly Detection <#1-llms-and-agents-for-anomaly-detection>`_

  * `1.1. From Our Group (USC FORTIS Lab and PyOD) <#11-from-our-group-usc-fortis-lab-and-pyod>`_
  * `1.2. LLMs and Foundation Models for Anomaly Detection <#12-llms-and-foundation-models-for-anomaly-detection>`_
  * `1.3. Detecting Anomalies and Failures in LLM Agents <#13-detecting-anomalies-and-failures-in-llm-agents>`_

* `2. Toolbox & Datasets <#2-toolbox--datasets>`_

  * `2.1. Multivariate Data <#21-multivariate-data>`_
  * `2.2. Time Series Outlier Detection <#22-time-series-outlier-detection>`_
  * `2.3. Graph Outlier Detection <#23-graph-outlier-detection>`_
  * `2.4. Image Anomaly Detection <#24-image-anomaly-detection>`_
  * `2.5. Streaming and Real-time Detection <#25-streaming-and-real-time-detection>`_
  * `2.6. Datasets <#26-datasets>`_

* `3. Benchmarks, Tutorials, Books & Courses <#3-benchmarks-tutorials-books--courses>`_

  * `3.1. Benchmarks <#31-benchmarks>`_
  * `3.2. Tutorials <#32-tutorials>`_
  * `3.3. Books <#33-books>`_
  * `3.4. Courses/Seminars/Videos <#34-coursesseminarsvideos>`_

* `4. Papers by Topic <#4-papers-by-topic>`_

  * `4.1. Overview & Survey Papers <#41-overview--survey-papers>`_
  * `4.2. Key Algorithms <#42-key-algorithms>`_
  * `4.3. Outlier Detection with Neural Networks <#43-outlier-detection-with-neural-networks>`_
  * `4.4. Automated Outlier Detection <#44-automated-outlier-detection>`_
  * `4.5. Weakly-Supervised Methods <#45-weakly-supervised-methods>`_
  * `4.6. Time Series Outlier Detection <#46-time-series-outlier-detection>`_
  * `4.7. Graph & Network Outlier Detection <#47-graph--network-outlier-detection>`_
  * `4.8. Image and Video Anomaly Detection <#48-image-and-video-anomaly-detection>`_
  * `4.9. Machine Learning Systems for Outlier Detection <#49-machine-learning-systems-for-outlier-detection>`_
  * `4.10. Interpretability <#410-interpretability>`_
  * `4.11. Outlier Detection in Evolving Data <#411-outlier-detection-in-evolving-data>`_
  * `4.12. Emerging and Interesting Topics <#412-emerging-and-interesting-topics>`_
  * `4.13. Outlier Detection Applications <#413-outlier-detection-applications>`_
  * `4.14. Outlier Detection in Other fields <#414-outlier-detection-in-other-fields>`_
  * `4.15. Fairness and Bias in Outlier Detection <#415-fairness-and-bias-in-outlier-detection>`_
  * `4.16. Active Anomaly Detection <#416-active-anomaly-detection>`_
  * `4.17. Interactive Outlier Detection <#417-interactive-outlier-detection>`_
  * `4.18. Isolation-Based Methods <#418-isolation-based-methods>`_
  * `4.19. Representation Learning in Outlier Detection <#419-representation-learning-in-outlier-detection>`_
  * `4.20. Outlier Ensembles <#420-outlier-ensembles>`_
  * `4.21. High-dimensional & Subspace Outliers <#421-high-dimensional--subspace-outliers>`_
  * `4.22. Feature Selection in Outlier Detection <#422-feature-selection-in-outlier-detection>`_

* `5. Key Conferences/Workshops/Journals <#5-key-conferencesworkshopsjournals>`_

  * `5.1. Conferences & Workshops <#51-conferences--workshops>`_
  * `5.2. Journals <#52-journals>`_

----

1. LLMs and Agents for Anomaly Detection
----------------------------------------

Large language models and agents are changing how anomaly detection is done, and LLM agents are themselves a new thing to monitor.

1.1. From Our Group (USC FORTIS Lab and PyOD)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Tools, benchmarks, and papers by the maintainer of this list and collaborators. `PyOD 3 <https://github.com/yzhao062/pyod>`_ lets agents such as Claude Code and Codex run detection through its ``od-expert`` skill and MCP server; `AD-AGENT <https://github.com/USC-FORTIS/AD-AGENT>`_ builds full detection pipelines from a natural-language request.

==============================================================================================================  ============================  =====  ============================  =====================================================================================================================================================================================
Paper Title                                                                                                     Venue                         Year   Ref                           Materials
==============================================================================================================  ============================  =====  ============================  =====================================================================================================================================================================================
AD-AGENT: A Multi-agent Framework for End-to-end Anomaly Detection                                              IJCNLP-AACL Findings          2025   [#Yang2025ADAGENT]_           `[PDF] <https://arxiv.org/abs/2505.12594>`_, `[Code] <https://github.com/USC-FORTIS/AD-AGENT>`_
AD-LLM: Benchmarking Large Language Models for Anomaly Detection                                                ACL Findings                  2025   [#Yang2024ADLLM]_             `[PDF] <https://arxiv.org/abs/2412.11142>`_, `[Code] <https://github.com/USC-FORTIS/AD-LLM>`_
NLP-ADBench: NLP Anomaly Detection Benchmark                                                                    EMNLP Findings                2025   [#Li2024NLPADBench]_          `[PDF] <https://arxiv.org/abs/2412.04784>`_, `[Code] <https://github.com/USC-FORTIS/NLP-ADBench>`_
PyOD 2: A Python Library for Outlier Detection with LLM-powered Model Selection                                 WWW Demo                      2025   [#Chen2025PyOD2]_             `[PDF] <https://arxiv.org/abs/2412.12154>`_, `[Code] <https://github.com/yzhao062/pyod>`_
Can Multimodal LLMs Perform Time Series Anomaly Detection?                                                      WWW                           2026   [#Xu2026VisualTimeAnomaly]_   `[PDF] <https://arxiv.org/abs/2502.17812>`_, `[Code] <https://github.com/mllm-ts/VisualTimeAnomaly>`_
LLM-Powered Text-Attributed Graph Anomaly Detection via Retrieval-Augmented Reasoning                           Preprint                      2025   [#Xu2025TAGAD]_               `[PDF] <https://arxiv.org/abs/2511.17584>`_, `[Code] <https://github.com/Flanders1914/TAG_AD>`_
==============================================================================================================  ============================  =====  ============================  =====================================================================================================================================================================================


1.2. LLMs and Foundation Models for Anomaly Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

==============================================================================================================  ============================  =====  ============================  =====================================================================================================================================================================================
Paper Title                                                                                                     Venue                         Year   Ref                           Materials
==============================================================================================================  ============================  =====  ============================  =====================================================================================================================================================================================
From Zero to Hero: Advancing Zero-Shot Foundation Models for Tabular Outlier Detection                          ICML                          2026   [#Ding2026From]_              `[PDF] <https://arxiv.org/abs/2602.03018>`_, `[Code] <https://github.com/psorus/Outformer>`_
Time-RA: Towards Time Series Reasoning for Anomaly Diagnosis with LLM Feedback                                  ACL Findings                  2026   [#Yang2026TimeRA]_            `[HTML] <https://aclanthology.org/2026.findings-acl.562/>`_, `[Code] <https://github.com/yyysjz1997/Time-RA>`_
LogLLM: Log-based Anomaly Detection Using Large Language Models                                                 TSE                           2026   [#Guan2026LogLLM]_            `[PDF] <https://arxiv.org/abs/2411.08561>`_, `[Code] <https://github.com/guanwei49/LogLLM>`_
When Foundation Models are One-Liners: Limitations and Future Directions for Time Series Anomaly Detection      ICLR                          2026   [#Zhu2026When]_               `[HTML] <https://proceedings.iclr.cc/paper_files/paper/2026/hash/cf70320e93c08b39b1b29a348097a376-Abstract-Conference.html>`_
AnomSeer: Reinforcing Multimodal LLMs to Reason for Time-Series Anomaly Detection                               ICML                          2026   [#Zhang2026AnomSeer]_         `[HTML] <https://proceedings.mlr.press/v306/zhang26aw.html>`_, `[Code] <https://github.com/jrzhang33/AnomSeer>`_
Towards Training-free Anomaly Detection with Vision and Language Foundation Models (LogSAD)                     CVPR                          2025   [#Zhang2025LogSAD]_           `[PDF] <https://arxiv.org/abs/2503.18325>`_, `[Code] <https://github.com/zhang0jhon/LogSAD>`_
MMAD: A Comprehensive Benchmark for Multimodal Large Language Models in Industrial Anomaly Detection            ICLR                          2025   [#Jiang2025MMAD]_             `[PDF] <https://arxiv.org/abs/2410.09453>`_, `[Code] <https://github.com/jam-cc/MMAD>`_
Delving into Large Language Models for Effective Time-Series Anomaly Detection                                  NeurIPS                       2025   [#Park2025LLMTSAD]_           `[PDF] <https://openreview.net/pdf?id=6rpy7X1Of8>`_, `[Code] <https://github.com/junwoopark92/LLM-TSAD>`_
Towards Zero-Shot Anomaly Detection and Reasoning with Multimodal Large Language Models                         CVPR                          2025   [#Xu2025ZeroShot]_            `[PDF] <https://arxiv.org/abs/2502.07601>`_, `[Code] <https://github.com/honda-research-institute/Anomaly-OneVision>`_
MoniTor: Exploiting Large Language Models with Instruction for Online Video Anomaly Detection                   NeurIPS                       2025   [#Yang2025MoniTor]_           `[HTML] <https://proceedings.neurips.cc/paper_files/paper/2025/hash/333e67fc4728f147d31608db3ca78e09-Abstract-Conference.html>`_, `[Code] <https://github.com/YsTvT/MoniTor>`_
AnoLLM: Large Language Models for Tabular Anomaly Detection                                                     ICLR                          2025   [#Tsai2025AnoLLM]_            `[HTML] <https://proceedings.iclr.cc/paper_files/paper/2025/hash/165bbd0a0a1b9470ec34d5afec582d2e-Abstract-Conference.html>`_, `[Code] <https://github.com/amazon-science/AnoLLM-large-language-models-for-tabular-anomaly-detection>`_
Can LLMs Understand Time Series Anomalies?                                                                      ICLR                          2025   [#Zhou2025Can]_               `[HTML] <https://proceedings.iclr.cc/paper_files/paper/2025/hash/05774fb74e863308c4b460c9f49f6918-Abstract-Conference.html>`_, `[Code] <https://github.com/Rose-STL-Lab/AnomLLM>`_
AnomalyGFM: Graph Foundation Model for Zero/Few-shot Anomaly Detection                                          KDD                           2025   [#Qiao2025AnomalyGFM]_        `[PDF] <https://arxiv.org/abs/2502.09254>`_, `[Code] <https://github.com/mala-lab/AnomalyGFM>`_
Do LVLMs Truly Understand Video Anomalies? Revealing Hallucination via Co-Occurrence Patterns                   NeurIPS                       2025   [#Zhang2025Do]_               `[HTML] <https://proceedings.neurips.cc/paper_files/paper/2025/hash/99b419554537c66bf27e5eb7a74c7de4-Abstract-Conference.html>`_
Large Language Models for Anomaly and Out-of-Distribution Detection: A Survey                                   NAACL Findings                2025   [#Xu2024LLMsurvey]_           `[PDF] <https://arxiv.org/abs/2409.01980>`_
AnomalyCLIP: Object-agnostic Prompt Learning for Zero-shot Anomaly Detection                                    ICLR                          2024   [#Zhou2024AnomalyCLIP]_       `[HTML] <https://proceedings.iclr.cc/paper_files/paper/2024/hash/d7b50b8ac2c781a12f26155f48310d8d-Abstract-Conference.html>`_, `[Code] <https://github.com/zqhang/AnomalyCLIP>`_
Harnessing Large Language Models for Training-free Video Anomaly Detection                                      CVPR                          2024   [#Zanella2024Harnessing]_     `[PDF] <https://arxiv.org/abs/2404.01014>`_, `[Code] <https://github.com/lucazanella/lavad>`_
AnomalyGPT: Detecting Industrial Anomalies Using Large Vision-Language Models                                   AAAI                          2024   [#Gu2024AnomalyGPT]_          `[PDF] <https://arxiv.org/abs/2308.15366>`_, `[Code] <https://github.com/CASIA-LMC-Lab/AnomalyGPT>`_
==============================================================================================================  ============================  =====  ============================  =====================================================================================================================================================================================


1.3. Detecting Anomalies and Failures in LLM Agents
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

==============================================================================================================  ============================  =====  ============================  =====================================================================================================================================================================================
Paper Title                                                                                                     Venue                         Year   Ref                           Materials
==============================================================================================================  ============================  =====  ============================  =====================================================================================================================================================================================
AgentRx: Diagnosing AI Agent Failures from Execution Trajectories                                               EMNLP Findings                2026   [#Barke2026AgentRx]_          `[HTML] <https://aclanthology.org/2026.findings-emnlp.598/>`_, `[Code] <https://github.com/microsoft/AgentRx>`_
AgentForesight: Online Auditing for Early Failure Prediction in Multi-Agent Systems                             NeurIPS                       2026   [#Zhang2026AgentForesight]_   `[PDF] <https://arxiv.org/abs/2605.08715>`_, `[Code] <https://github.com/ZBox1005/AgentForesight>`_
Explainable and Fine-Grained Safeguarding of LLM Multi-Agent Systems via Bi-Level Graph Anomaly Detection       ACL                           2026   [#Pan2026Explainable]_        `[HTML] <https://aclanthology.org/2026.acl-long.1407/>`_, `[Code] <https://github.com/CampanulaBells/XG-Guard>`_
==============================================================================================================  ============================  =====  ============================  =====================================================================================================================================================================================


----

2. Toolbox & Datasets
---------------------

[**Python**, **LLM Agent**] `PyOD 3 <https://github.com/yzhao062/pyod>`_\ : 61 detectors for tabular, time series, graph, text, image, and audio data behind one API. Its ADEngine plans, runs, and compares detectors, and agents can drive it through the ``od-expert`` skill (Claude Code, Codex) or an MCP server.

[**Python**, **LLM Agent**] `AD-AGENT (OpenAD) <https://github.com/USC-FORTIS/AD-AGENT>`_\ : A multi-agent framework that turns natural-language instructions into executable anomaly detection pipelines, using libraries such as PyOD and PyGOD.

2.1. Multivariate Data
^^^^^^^^^^^^^^^^^^^^^^

[**Python**, **GPU**] `TOD: Tensor-based Outlier Detection (PyTOD) <https://github.com/yzhao062/pytod>`_: A general GPU-accelerated framework for outlier detection.

[**Python**] `Python Streaming Anomaly Detection (PySAD) <https://github.com/selimfirat/pysad>`_\ : A streaming anomaly detection framework with more than 50 online multivariate and univariate detectors, calibrated alerts, and drift handling. It can also wrap PyOD detectors.

[**Python**] `Scikit-learn Novelty and Outlier Detection <http://scikit-learn.org/stable/modules/outlier_detection.html>`_. It supports some popular algorithms like LOF, Isolation Forest, and One-class SVM.

[**Python**] `Scalable Unsupervised Outlier Detection (SUOD) <https://github.com/yzhao062/suod>`_\ : SUOD (Scalable Unsupervised Outlier Detection) is an acceleration framework for large-scale unsupervised outlier detector training and prediction, on top of PyOD.

[**Julia**] `OutlierDetection.jl <https://github.com/OutlierDetectionJL/OutlierDetection.jl>`_\ : OutlierDetection.jl is a Julia toolkit for detecting outlying objects, also known as anomalies.

[**Java**] `ELKI: Environment for Developing KDD-Applications Supported by Index-Structures <https://elki-project.github.io/>`_\ :
ELKI is an open source (AGPLv3) data mining software written in Java. The focus of ELKI is research in algorithms, with an emphasis on unsupervised methods in cluster analysis and outlier detection.

[**Java**] `RapidMiner Anomaly Detection Extension <https://github.com/Markus-Go/rapidminer-anomalydetection>`_\ : The Anomaly Detection Extension for RapidMiner comprises the most well know unsupervised anomaly detection algorithms, assigning individual anomaly scores to data rows of example sets. It allows you to find data, which is significantly different from the normal, without the need for the data being labeled.

[**R**] `CRAN Task View: Anomaly Detection with R <https://cran.r-project.org/web/views/AnomalyDetection.html>`_\ : This CRAN task view contains a list of packages that can be used for anomaly detection with R.

[**R**] `outliers package <https://cran.r-project.org/web/packages/outliers/index.html>`_\ : A collection of some tests commonly used for identifying outliers in R.

[**Matlab**] `Anomaly Detection Toolbox - Beta <http://dsmi-lab-ntust.github.io/AnomalyDetectionToolbox/>`_\ : A collection of popular outlier detection algorithms in Matlab.


2.2. Time Series Outlier Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

[**Python**] `TODS <https://github.com/datamllab/tods>`_\ : TODS is a full-stack automated machine learning system for outlier detection on multivariate time-series data.

[**Python**] `skyline <https://github.com/earthgecko/skyline>`_\ : Skyline is a near real time anomaly detection system.

[**Python**] `banpei <https://github.com/tsurubee/banpei>`_\ : Banpei is a Python package of the anomaly detection.

[**Python**] `telemanom <https://github.com/khundman/telemanom>`_\ : A framework for using LSTMs to detect anomalies in multivariate time series data.

[**Python**] `DeepADoTS <https://github.com/KDD-OpenSource/DeepADoTS>`_\ : A benchmarking pipeline for anomaly detection on time series data for multiple state-of-the-art deep learning methods.

[**Python**] `NAB: The Numenta Anomaly Benchmark <https://github.com/numenta/NAB>`_\ : NAB is a novel benchmark for evaluating algorithms for anomaly detection in streaming, real-time applications.

[**Python**] `TimeEval <https://github.com/TimeEval/TimeEval>`_\ : An evaluation tool for time series anomaly detection algorithms. Its collection of more than 700 benchmark datasets is a separate download.

[**Python**] `CueObserve <https://github.com/cuebook/CueObserve>`_\ : Anomaly detection on SQL data warehouses and databases.

[**Python**] `Chaos Genius <https://github.com/chaos-genius/chaos_genius>`_\ : ML powered analytics engine for outlier/anomaly detection and root cause analysis. The repository is archived.

[**Python**] `ts-detection <https://github.com/KereMath/ts-detection>`_\ : A pretrained detector for univariate time series that marks point and collective anomalies and mean, variance and trend shifts with their positions. It is trained on the BeTiSe benchmark.

[**R**] `CRAN Task View: Anomaly Detection with R <https://cran.r-project.org/web/views/AnomalyDetection.html>`_\ : This CRAN task view contains a list of packages that can be used for anomaly detection with R.

[**R**] `AnomalyDetection <https://github.com/twitter/AnomalyDetection>`_\ : AnomalyDetection is an open-source R package to detect anomalies which is robust, from a statistical standpoint, in the presence of seasonality and an underlying trend. The repository is archived.

[**R**] `anomalize <https://cran.r-project.org/web/packages/anomalize/>`_\ : A "tidy" workflow for detecting anomalies in data. Its authors now recommend ``timetk::anomalize()``.


2.3. Graph Outlier Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

[**Python**] `Python Graph Outlier Detection (PyGOD) <https://github.com/pygod-team/pygod/>`_\ : PyGOD is a Python library for graph outlier detection (anomaly detection). It includes more than 10 latest graph-based detection algorithms


2.4. Image Anomaly Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

[**Python**] `Anomalib <https://github.com/open-edge-platform/anomalib>`_\ : A library of image anomaly detection algorithms with training, benchmarking, and edge inference.


2.5. Streaming and Real-time Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

[**Python**] `River <https://github.com/online-ml/river>`_\ : An online machine learning library whose anomaly module includes streaming detectors such as Half-Space Trees and LODA.

[**Java**] `OpenSearch Anomaly Detection <https://github.com/opensearch-project/anomaly-detection>`_\ : The successor of the Open Distro for Elasticsearch plugin. It builds on Amazon's `Random Cut Forest <https://github.com/aws/random-cut-forest-by-aws>`_ library.


2.6. Datasets
^^^^^^^^^^^^^

**ADBench**\ : 57 tabular datasets with 30 algorithms: https://github.com/Minqi824/ADBench

**TSB-AD**\ : 1,070 curated time series from 40 datasets: https://github.com/TheDatumOrg/TSB-AD

**Loghub**\ : System log datasets for log analytics and anomaly detection: https://github.com/logpai/loghub

**NLP-ADBench**\ : NLP anomaly detection benchmark and datasets: https://github.com/USC-FORTIS/NLP-ADBench

**ELKI Outlier Datasets**\ : https://elki-project.github.io/datasets/outlier

**Outlier Detection DataSets (ODDS)**\ : https://shebuti.com/outlier-detection-datasets-odds/

**Unsupervised Anomaly Detection Dataverse**\ : https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/OPQMVF

**Anomaly Detection Meta-Analysis Benchmarks**\ : https://ir.library.oregonstate.edu/concern/datasets/47429f155

**Skoltech Anomaly Benchmark (SKAB)**\ : https://github.com/waico/skab

**BeTiSe**\ : Synthetic univariate time series with labeled point and collective anomalies and mean, variance and trend shifts, with their generator: https://github.com/ismailguzel/betise


----

3. Benchmarks, Tutorials, Books & Courses
-----------------------------------------

3.1. Benchmarks
^^^^^^^^^^^^^^^

=============  ======================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Data Types     Paper Title                                                                                             Venue                         Year   Ref                           Materials
=============  ======================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Graph          DyGADBench: A Comprehensive Benchmark for Anomaly Detection in Dynamic Graphs                           KDD                           2026   [#Mezhoudi2026DyGADBench]_    `[HTML] <https://fin-ai-lab.telecom-paris.fr/en/publications/dygadbench-a-comprehensive-benchmark-for-anomaly-detection-in-dyn/>`_, `[Code] <https://github.com/Dastamn/dgadb>`_
Tabular        ReTabAD: A Benchmark for Restoring Semantic Context in Tabular Anomaly Detection                        ICLR                          2026   [#Yoon2026ReTabAD]_           `[HTML] <https://proceedings.iclr.cc/paper_files/paper/2026/hash/19ba2b9448d5de25826f6eb408dab194-Abstract-Conference.html>`_, `[Code] <https://github.com/yoonsanghyu/ReTabAD>`_
Tabular        Rethinking Weak Supervision in Anomaly Detection: A Comprehensive Benchmark                             KDD                           2026   [#Yao2026Rethinking]_         `[PDF] <https://arxiv.org/abs/2605.26068>`_, `[Code] <https://github.com/SUFE-AILAB/WSADBench>`_
Time-series    mTSBench: Benchmarking Multivariate Time Series Anomaly Detection and Model Selection at Scale          TMLR                          2026   [#Zhou2026mTSBench]_          `[PDF] <https://arxiv.org/abs/2506.21550>`_, `[Code] <https://github.com/PLAN-Lab/mTSBench>`_
Time-series    European Space Agency Dataset and Benchmark for Real-World Anomaly Detection in Spacecraft Time Series  DMLR                          2026   [#Kotowski2026European]_      `[PDF] <https://data.mlr.press/assets/pdf/v03-23.pdf>`_, `[Code] <https://github.com/kplabs-pl/ESA-ADB>`_
NLP            Text-ADBench: Text Anomaly Detection Benchmark Based on LLM Embeddings                                  TNNLS                         2026   [#Xiao2026TextADBench]_       `[PDF] <https://arxiv.org/abs/2507.12295>`_, `[Code] <https://github.com/jicongfan/Text-Anomaly-Detection-Benchmark>`_
Image          The MVTec AD 2 Dataset: Advanced Scenarios for Unsupervised Anomaly Detection                           IJCV                          2026   [#HecklerKram2026MVTec]_      `[PDF] <https://arxiv.org/abs/2503.21622>`_
NLP            NLP-ADBench: NLP Anomaly Detection Benchmark                                                            EMNLP Findings                2025   [#Li2024NLPADBench]_          `[PDF] <https://arxiv.org/abs/2412.04784>`_, `[Code] <https://github.com/USC-FORTIS/NLP-ADBench>`_
NLP            AD-LLM: Benchmarking Large Language Models for Anomaly Detection                                        ACL Findings                  2025   [#Yang2024ADLLM]_             `[PDF] <https://arxiv.org/abs/2412.11142>`_, `[Code] <https://github.com/USC-FORTIS/AD-LLM>`_
Graph          Unifying Unsupervised Graph-Level Anomaly Detection and Out-of-Distribution Detection: A Benchmark      ICLR                          2025   [#Wang2025Unifying]_          `[HTML] <https://proceedings.iclr.cc/paper_files/paper/2025/hash/e58fa42d4b7a798eef8d0d75098f87ad-Abstract-Conference.html>`_, `[Code] <https://github.com/UB-GOLD/UB-GOLD>`_
Time-series    TAB: Unified Benchmarking of Time Series Anomaly Detection Methods                                      VLDB                          2025   [#Qiu2025TAB]_                `[PDF] <https://arxiv.org/abs/2506.18046>`_, `[Code] <https://github.com/decisionintelligence/TAB>`_
Time-series    The Elephant in the Room: Towards A Reliable Time-Series Anomaly Detection Benchmark                    NeurIPS D&B                   2024   [#Liu2024Elephant]_           `[Homepage] <https://nips.cc/virtual/2024/poster/97690>`_, `[PDF] <https://papers.nips.cc/paper_files/paper/2024/file/c3f3c690b7a99fba16d0efd35cb83b2c-Paper-Datasets_and_Benchmarks_Track.pdf>`_, `[Code] <https://github.com/TheDatumOrg/TSB-AD>`_
Graph          GADBench: Revisiting and Benchmarking Supervised Graph Anomaly Detection                                NeurIPS                       2023   [#Tang2023GADBench]_          `[PDF] <https://arxiv.org/abs/2306.12251>`_, `[Code] <https://github.com/squareRoot3/GADBench>`_
Tabular        ADGym: Design Choices for Deep Anomaly Detection                                                        NeurIPS                       2023   [#Jiang2023adgym]_            `[PDF] <https://arxiv.org/abs/2309.15376>`_, `[Code] <https://github.com/Minqi824/ADGym>`_
Graph          BOND: Benchmarking Unsupervised Outlier Node Detection on Static Attributed Graphs                      NeurIPS                       2022   [#Liu2022Benchmarking]_       `[PDF] <https://arxiv.org/abs/2206.10071>`_, `[Code] <https://github.com/pygod-team/pygod/tree/main/benchmark>`_
Tabular        ADBench: Anomaly Detection Benchmark                                                                    NeurIPS                       2022   [#Han2022Adbench]_            `[PDF] <https://arxiv.org/abs/2206.09426>`_, `[Code] <https://github.com/Minqi824/ADBench>`_
Time-series    Revisiting Time Series Outlier Detection: Definitions and Benchmarks                                    NeurIPS                       2021   [#Lai2021Revisiting]_         `[PDF] <https://openreview.net/pdf?id=r8IvOsnHchr>`_, `[Code] <https://github.com/datamllab/tods/tree/benchmark>`_
Image          MVTec AD — A Comprehensive Real-World Dataset for Unsupervised Anomaly Detection                        CVPR                          2019   [#Bergmann2019MVTec]_         `[PDF] <https://www.mvtec.com/fileadmin/Redaktion/mvtec.com/05_research_teaching/datasets/mvtec_ad.pdf>`_
=============  ======================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================


3.2. Tutorials
^^^^^^^^^^^^^^

==========================================================================================  ============================================  =====  ============================  ==========================================================================================================================================================================
Tutorial Title                                                                              Venue                                         Year   Ref                           Materials
==========================================================================================  ============================================  =====  ============================  ==========================================================================================================================================================================
Foundation Models in Visual Anomaly Detection: Advances, Challenges, and Applications       ICCV                                          2025   [#Zhu2025Foundation]_         `[HTML] <https://sites.google.com/view/iccv2025-tutorial-fm-driven-ad/home>`_
Deep Learning for Graph Anomaly Detection                                                   IJCAI                                         2025   [#Qiao2025Deep]_              `[HTML] <https://sites.google.com/view/ijcai-tutorial-on-ad/home>`_, `[Code] <https://github.com/mala-lab/Awesome-Deep-Graph-Anomaly-Detection>`_
Advances in Time-Series Anomaly Detection: Algorithms, Benchmarks, and Evaluation Measures  KDD                                           2025   [#Paparrizos2025Advances]_    `[HTML] <https://thedatumorg.github.io/TSAD-Tutorial/>`_, `[Code] <https://github.com/thedatumorg/TSAD-Tutorial>`_
Trustworthy Anomaly Detection                                                               SDM                                           2024   [#Yuan2024Trustworthy]_       `[HTML] <https://yuan.shuhan.org/talks/SDM24/>`_
Recent Advances in Anomaly Detection                                                        CVPR                                          2023   [#Pang2023recent]_            `[HTML] <https://sites.google.com/view/cvpr2023-tutorial-on-ad/>`_, `[Video] <https://www.youtube.com/watch?v=dXxrzWeybBo&feature=youtu.be>`_
Deep Learning for Anomaly Detection                                                         WSDM                                          2021   [#Pang2021Deep]_              `[HTML] <https://sites.google.com/site/gspangsite/wsdm21_tutorial>`_
Toward Explainable Deep Anomaly Detection                                                   KDD                                           2021   [#Pang2021Toward]_            `[HTML] <https://sites.google.com/site/gspangsite/kdd21_tutorial>`_
Deep Learning for Anomaly Detection                                                         KDD                                           2020   [#Wang2020Deep]_              `[HTML] <https://sites.google.com/view/kdd2020deepeye/home>`_, `[Video] <https://www.youtube.com/watch?v=Fn0qDbKL3UI&list=PLn0nrSd4xjja7AD3aY9Jxmr820gx59EQC&index=66>`_
Which Outlier Detector Should I use?                                                        ICDM                                          2018   [#Ting2018Which]_             `[PDF] <https://ieeexplore.ieee.org/document/8594824>`_
Outlier detection techniques                                                                ACM SIGKDD                                    2010   [#Kriegel2010Outlier]_        `[PDF] <https://imada.sdu.dk/~zimek/publications/KDD2010/kdd10-outlier-tutorial.pdf>`_
Data mining for anomaly detection                                                           PKDD                                          2008   [#Lazarevic2008Data]_         `[Video] <http://videolectures.net/ecmlpkdd08_lazarevic_dmfa/>`_
==========================================================================================  ============================================  =====  ============================  ==========================================================================================================================================================================


3.3. Books
^^^^^^^^^^

`Outlier Analysis <https://link.springer.com/book/10.1007/978-3-319-47578-3>`_
by Charu Aggarwal: Classical text book covering most of the outlier analysis techniques.
A **must-read** for people in the field of outlier detection. `[Preview.pdf] <http://charuaggarwal.net/outlierbook.pdf>`_

`Outlier Ensembles: An Introduction <https://www.springer.com/gp/book/9783319547640>`_
by Charu Aggarwal and Saket Sathe: Great intro book for ensemble learning in outlier analysis.

`Data Mining: Concepts and Techniques (3rd) <https://www.elsevier.com/books/data-mining-concepts-and-techniques/han/978-0-12-381479-1>`_
by Jiawei Han and Micheline Kamber and Jian Pei: Chapter 12 discusses outlier detection with many key points. `[Google Search] <https://www.google.ca/search?&q=data+mining+jiawei+han&oq=data+ming+jiawei>`_


3.4. Courses/Seminars/Videos
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

**Get started with the Anomaly Detection API (by IBM)**\ :
`[See Website] <https://developer.ibm.com/learningpaths/get-started-anomaly-detection-api/>`_

**Practical Anomaly Detection by appliedAI Institute**\:
`[See Website] <https://transferlab.ai/trainings/practical-anomaly-detection/>`_, `[See Video] <https://www.youtube.com/watch?v=sEoMIDARpJ0&list=PLz6xKPm1Bnd6cDDgct3MDhNWJuPXzsmyW>`_, `[See GitHub] <https://github.com/aai-institute/tfl-training-practical-anomaly-detection>`_

**Coursera Real-Time Cyber Threat Detection and Mitigation partly covers the topic**\ :
`[See Video] <https://www.coursera.org/learn/real-time-cyber-threat-detection>`_

**Machine Learning Specialization, Course 3, by Andrew Ng covers anomaly detection**\ :
`[See Website] <https://www.coursera.org/learn/unsupervised-learning-recommenders-reinforcement-learning>`_

**Udemy Outlier Detection Algorithms in Data Mining and Data Science**\ :
`[See Video] <https://www.udemy.com/outlier-detection-techniques/>`_

**Stanford Data Mining for Cyber Security** also covers part of anomaly detection techniques\ :
`[See Video] <http://web.stanford.edu/class/cs259d/>`_

**UIUC CS 598MCC Network Security (Spring 2013)** includes an introductory anomaly detection lecture by Anupam Das that draws on the survey by Chandola et al.\ :
`[See Website] <https://caesar.web.engr.illinois.edu/courses/CS598.S13/syllabus.html>`_, `[See Slides] <https://caesar.web.engr.illinois.edu/courses/CS598.S13/slides/anupam_anomalydt.ppt>`_


----

4. Papers by Topic
------------------

Papers are listed newest first in each table. Applications are grouped by field, and the key algorithms in 4.2 keep their own order.

4.1. Overview & Survey Papers
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

======================================================================================================================  ==================================  =====  ============================  ==========================================================================================================================================================================
Paper Title                                                                                                             Venue                               Year   Ref                           Materials
======================================================================================================================  ==================================  =====  ============================  ==========================================================================================================================================================================
Anomaly Detection and Generation with Diffusion Models: A Survey                                                        TPAMI                               2026   [#Liu2026Anomaly]_            `[PDF] <https://arxiv.org/abs/2506.09368>`_
Foundation Models and Transformers for Anomaly Detection: A Survey                                                      Information Fusion                  2026   [#Ammar2026Foundation]_       `[PDF] <https://arxiv.org/abs/2507.15905>`_
Multi-Modal Anomaly Detection: A Survey                                                                                 IEEE TBD                            2026   [#Mou2026MultiModal]_         `[PDF] <https://arxiv.org/abs/2608.24937>`_
Deep Learning for Video Anomaly Detection: A Review                                                                     TNNLS                               2026   [#Wu2026Deep]_                `[PDF] <https://arxiv.org/abs/2409.05383>`_, `[Code] <https://github.com/Roc-Ng/DeepVAD>`_
AD-LLM: Benchmarking Large Language Models for Anomaly Detection                                                        ACL Findings                        2025   [#Yang2024ADLLM]_             `[PDF] <https://arxiv.org/abs/2412.11142>`_, `[Code] <https://github.com/USC-FORTIS/AD-LLM>`_
Large Language Models for Anomaly and Out-of-Distribution Detection: A Survey                                           NAACL Findings                      2025   [#Xu2024LLMsurvey]_           `[PDF] <https://arxiv.org/abs/2409.01980>`_
Deep Learning Advancements in Anomaly Detection: A Comprehensive Survey                                                 IEEE IoTJ                           2025   [#Huang2025Deep]_             `[PDF] <https://arxiv.org/abs/2503.13195>`_
Graph Anomaly Detection in Time Series: A Survey                                                                        TPAMI                               2025   [#Ho2025Graph]_               `[PDF] <https://arxiv.org/abs/2302.00058>`_
Deep Graph Anomaly Detection: A Survey and New Perspectives                                                             TKDE                                2025   [#Qiao2025DeepGraph]_         `[PDF] <https://arxiv.org/abs/2409.09957>`_, `[Code] <https://github.com/mala-lab/Awesome-Deep-Graph-Anomaly-Detection>`_
A Survey on RGB, 3D, and Multimodal Approaches for Unsupervised Industrial Image Anomaly Detection                      Information Fusion                  2025   [#Lin2025Survey]_             `[PDF] <https://arxiv.org/abs/2410.21982>`_, `[Code] <https://github.com/Sunny5250/Awesome-Multi-Setting-UIAD>`_
Generalized Out-of-Distribution Detection and Beyond in Vision Language Model Era: A Survey                             TMLR                                2025   [#Miyai2025Generalized]_      `[PDF] <https://arxiv.org/abs/2407.21794>`_
Self-Supervised Anomaly Detection in Computer Vision and Beyond: A Survey and Outlook                                   Neural Networks                     2024   [#Hojjati2022Self]_           `[PDF] <https://arxiv.org/pdf/2205.05173.pdf>`_
Deep Learning for Time Series Anomaly Detection: A Survey                                                               CSUR                                2024   [#Darban2024Deep]_            `[PDF] <https://arxiv.org/abs/2211.05244>`_, `[Code] <https://github.com/zamanzadeh/ts-anomaly-benchmark>`_
Deep Industrial Image Anomaly Detection: A Survey                                                                       Machine Intelligence Research       2024   [#Liu2024Deep]_               `[PDF] <https://arxiv.org/abs/2301.11514>`_, `[Code] <https://github.com/M-3LAB/awesome-industrial-anomaly-detection>`_
Generalized Out-of-Distribution Detection: A Survey                                                                     IJCV                                2024   [#Yang2024Generalized]_       `[PDF] <https://arxiv.org/abs/2110.11334>`_
Weakly supervised anomaly detection: A survey                                                                           Preprint                            2023   [#Jiang2023weakly]_           `[PDF] <https://arxiv.org/abs/2302.04549>`_, `[PDF] <https://github.com/yzhao062/wsad>`_
Deep Learning for Anomaly Detection in Log Data: A Survey                                                               Machine Learning with Applications  2023   [#Landauer2023Deep]_          `[PDF] <https://arxiv.org/abs/2207.03820>`_
A Unified Survey on Anomaly, Novelty, Open-Set, and Out-of-Distribution Detection: Solutions and Future Challenges      TMLR                                2022   [#Salehi2021A]_               `[PDF] <https://arxiv.org/pdf/2110.14051.pdf>`_
Deep Learning for Anomaly Detection: A Review                                                                           CSUR                                2021   [#Pang2020Deep]_              `[PDF] <https://arxiv.org/pdf/2007.02500.pdf>`_
A Comprehensive Survey on Graph Anomaly Detection with Deep Learning                                                    TKDE                                2021   [#Ma2021A]_                   `[PDF] <https://arxiv.org/pdf/2106.07178.pdf>`_
Revisiting Time Series Outlier Detection: Definitions and Benchmarks                                                    NeurIPS                             2021   [#Lai2021Revisiting]_         `[PDF] <https://openreview.net/pdf?id=r8IvOsnHchr>`_, `[Code] <https://github.com/datamllab/tods/tree/benchmark>`_
A review on outlier/anomaly detection in time series data                                                               CSUR                                2021   [#BlazquezGarcia2021review]_  `[PDF] <https://arxiv.org/abs/2002.04236>`_
Anomalous Example Detection in Deep Learning: A Survey                                                                  IEEE Access                         2020   [#Bulusu2020Deep]_            `[PDF] <https://arxiv.org/pdf/2003.06979.pdf>`_
Anomaly detection in univariate time-series: A survey on the state-of-the-art                                           Preprint                            2020   [#Braei2020Anomaly]_          `[PDF] <https://arxiv.org/pdf/2004.00433.pdf>`_
Research Issues in Outlier Detection                                                                                    Book Chapter                        2019   [#Suri2019Research]_          `[HTML] <https://link.springer.com/chapter/10.1007/978-3-030-05127-3_3>`_
Quantitative comparison of unsupervised anomaly detection algorithms for intrusion detection                            SAC                                 2019   [#Falcao2019Quantitative]_    `[HTML] <https://dl.acm.org/citation.cfm?id=3297314>`_
Progress in Outlier Detection Techniques: A Survey                                                                      IEEE Access                         2019   [#Wang2019Progress]_          `[PDF] <https://ieeexplore.ieee.org/iel7/6287639/8600701/08786096.pdf>`_
Deep learning for anomaly detection: A survey                                                                           Preprint                            2019   [#Chalapathy2019Deep]_        `[PDF] <https://arxiv.org/pdf/1901.03407.pdf>`_
A comparative evaluation of outlier detection algorithms: Experiments and analyses                                      Pattern Recognition                 2018   [#Domingues2018A]_            `[PDF] <https://www.researchgate.net/publication/320025854_A_comparative_evaluation_of_outlier_detection_algorithms_Experiments_and_analyses>`_
On the evaluation of unsupervised outlier detection: measures, datasets, and an empirical study                         DMKD                                2016   [#Campos2016On]_              `[HTML] <https://link.springer.com/article/10.1007/s10618-015-0444-8>`_, `[SLIDES] <https://imada.sdu.dk/~zimek/InvitedTalks/TUVienna-2016-05-18-outlier-evaluation.pdf>`_
A comparative evaluation of unsupervised anomaly detection algorithms for multivariate data                             PLOS ONE                            2016   [#Goldstein2016A]_            `[PDF] <http://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0152173&type=printable>`_
A meta-analysis of the anomaly detection problem                                                                        Preprint                            2015   [#Emmott2015A]_               `[PDF] <https://arxiv.org/pdf/1503.01158.pdf>`_
Anomaly detection: A survey                                                                                             CSUR                                2009   [#Chandola2009Anomaly]_       `[PDF] <https://www.vs.inf.ethz.ch/edu/HS2011/CPS/papers/chandola09_anomaly-detection-survey.pdf>`_
A survey of outlier detection methodologies                                                                             ARTIF INTELL REV                    2004   [#Hodge2004A]_                `[PDF] <https://www-users.cs.york.ac.uk/vicky/myPapers/Hodge+Austin_OutlierDetection_AIRE381.pdf>`_
======================================================================================================================  ==================================  =====  ============================  ==========================================================================================================================================================================


4.2. Key Algorithms
^^^^^^^^^^^^^^^^^^^

`Python Outlier Detection (PyOD) <https://github.com/yzhao062/pyod>`_ implements these algorithms, with a single autoencoder in place of the autoencoder ensemble.

====================  =================================================================================================  =================================  =====  ===========================  ==============================================================================================================================================================================================
Abbreviation          Paper Title                                                                                        Venue                              Year   Ref                          Materials
====================  =================================================================================================  =================================  =====  ===========================  ==============================================================================================================================================================================================
kNN                   Efficient algorithms for mining outliers from large data sets                                      ACM SIGMOD Record                  2000   [#Ramaswamy2000Efficient]_   `[HTML] <https://doi.org/10.1145/342009.335437>`_
KNN                   Fast outlier detection in high dimensional spaces                                                  PKDD                               2002   [#Angiulli2002Fast]_         `[PDF] <https://www.researchgate.net/profile/Clara_Pizzuti/publication/220699183_Fast_Outlier_Detection_in_High_Dimensional_Spaces/links/542ea6a60cf27e39fa9635c6.pdf>`_
LOF                   LOF: identifying density-based local outliers                                                      ACM SIGMOD Record                  2000   [#Breunig2000LOF]_           `[PDF] <http://www.dbs.ifi.lmu.de/Publikationen/Papers/LOF.pdf>`_
IForest               Isolation forest                                                                                   ICDM                               2008   [#Liu2008Isolation]_         `[PDF] <https://cs.nju.edu.cn/zhouzh/zhouzh.files/publication/icdm08b.pdf>`_
OCSVM                 Estimating the support of a high-dimensional distribution                                          Neural Computation                 2001   [#Scholkopf2001Estimating]_  `[PDF] <https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-99-87.pdf>`_
AutoEncoder Ensemble  Outlier detection with autoencoder ensembles                                                       SDM                                2017   [#Chen2017Outlier]_          `[PDF] <http://saketsathe.net/downloads/autoencode.pdf>`_
COPOD                 COPOD: Copula-Based Outlier Detection                                                              ICDM                               2020   [#Li2020COPOD]_              `[PDF] <https://arxiv.org/abs/2009.09463>`_
ECOD                  ECOD: Unsupervised Outlier Detection Using Empirical Cumulative Distribution Functions             TKDE                               2022   [#Li2021ECOD]_               `[PDF] <https://arxiv.org/abs/2201.00382>`_
====================  =================================================================================================  =================================  =====  ===========================  ==============================================================================================================================================================================================


4.3. Outlier Detection with Neural Networks
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

==================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Paper Title                                                                                         Venue                         Year   Ref                           Materials
==================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Denoising without Diffusion: Fixed-Noise Denoiser Anomaly Detection in Tabular Data                 ICML                          2026   [#Hirth2026Denoising]_        `[HTML] <https://proceedings.mlr.press/v306/hirth26a.html>`_
Towards One-for-All Anomaly Detection for Tabular Data                                              ICML                          2026   [#Li2026OneforAll]_           `[HTML] <https://proceedings.mlr.press/v306/li26du.html>`_, `[Code] <https://github.com/Shiy-Li/OFA-TAD>`_
Scalable, Explainable and Provably Robust Anomaly Detection with One-Step Flow Matching             NeurIPS                       2025   [#Li2025Scalable]_            `[HTML] <https://papers.nips.cc/paper_files/paper/2025/hash/7f2223201858b6ff4cc1832d8856459b-Abstract-Conference.html>`_, `[Code] <https://github.com/ZhongLIFR/TCCM-NIPS>`_
On Diffusion Modeling for Anomaly Detection                                                         ICLR                          2024   [#Livernoche2024Diffusion]_   `[HTML] <https://proceedings.iclr.cc/paper_files/paper/2024/hash/6dfd16ff880a63fee9f6469fee58a496-Abstract-Conference.html>`_, `[Code] <https://github.com/vicliv/DTE>`_
Fascinating Supervisory Signals and Where to Find Them: Deep Anomaly Detection with Scale Learning  ICML                          2023   [#Xu2023Fascinating]_         `[PDF] <https://arxiv.org/abs/2305.16114>`_, `[Code] <https://github.com/xuhongzuo/scale-learning>`_
MAD-GAN: Multivariate Anomaly Detection for Time Series Data with Generative Adversarial Networks   ICANN                         2019   [#Li2019MAD]_                 `[PDF] <https://arxiv.org/pdf/1901.04997.pdf>`_, `[Code] <https://github.com/LiDan456/MAD-GANs>`_
Generative Adversarial Active Learning for Unsupervised Outlier Detection                           TKDE                          2019   [#Liu2019Generative]_         `[PDF] <https://arxiv.org/pdf/1809.10816.pdf>`_, `[Code] <https://github.com/leibinghe/GAAL-based-outlier-detection>`_
Deep Anomaly Detection with Outlier Exposure                                                        ICLR                          2019   [#Hendrycks2019Deep]_         `[PDF] <https://arxiv.org/pdf/1812.04606.pdf>`_, `[Code] <https://github.com/hendrycks/outlier-exposure>`_
Unsupervised Anomaly Detection With LSTM Neural Networks                                            TNNLS                         2019   [#Ergen2019Unsupervised]_     `[PDF] <https://arxiv.org/pdf/1710.09207.pdf>`_, `[IEEE] <https://ieeexplore.ieee.org/document/8836638>`_,
Effective End-to-end Unsupervised Outlier Detection via Inlier Priority of Discriminative Network   NeurIPS                       2019   [#Wang2019Effective]_         `[PDF] <https://papers.nips.cc/paper/8830-effective-end-to-end-unsupervised-outlier-detection-via-inlier-priority-of-discriminative-network.pdf>`_ `[Code] <https://github.com/demonzyj56/E3Outlier>`_
Detecting spacecraft anomalies using lstms and nonparametric dynamic thresholding                   KDD                           2018   [#Hundman2018Detecting]_      `[PDF] <https://arxiv.org/pdf/1802.04431.pdf>`_, `[Code] <https://github.com/khundman/telemanom>`_
Deep Autoencoding Gaussian Mixture Model for Unsupervised Anomaly Detection                         ICLR                          2018   [#Zong2018Deep]_              `[PDF] <http://www.cs.ucsb.edu/~bzong/doc/iclr18-dagmm.pdf>`_, `[Code] <https://github.com/danieltan07/dagmm>`_
==================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================


4.4. Automated Outlier Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

============================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Paper Title                                                                                                   Venue                         Year   Ref                           Materials
============================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Automatic Unsupervised Ensemble Outlier Model Selection                                                       ICML                          2026   [#Phan2026Automatic]_         `[HTML] <https://proceedings.mlr.press/v306/phan26a.html>`_, `[Code] <https://github.com/ph-phuc/MetaEns>`_
Fast Unsupervised Deep Outlier Model Selection with Hypernetworks                                             KDD                           2024   [#Ding2024HYPER]_             `[PDF] <https://arxiv.org/abs/2307.10529>`_, `[Code] <https://github.com/xyvivian/HYPER>`_
HPOD: Hyperparameter Optimization for Unsupervised Outlier Detection                                          AutoML                        2024   [#Zhao2024HPOD]_              `[PDF] <https://arxiv.org/abs/2208.11727>`_, `[Code] <https://github.com/yzhao062/HPOD>`_
DSV: An Alignment Validation Loss for Self-supervised Outlier Model Selection                                 ECML-PKDD                     2023   [#Yoo2023DSV]_                `[PDF] <https://arxiv.org/abs/2307.06534>`_, `[Code] <https://github.com/jaeminyoo/DSV>`_
The Need for Unsupervised Outlier Model Selection: A Review and Evaluation of Internal Evaluation Strategies  SIGKDD Explorations           2023   [#Ma2023UOMS]_                `[HTML] <https://dl.acm.org/doi/abs/10.1145/3606274.3606277>`_, `[Code] <https://github.com/yzhao062/UOMS>`_
AutoML: state of the art with a focus on anomaly detection, challenges, and research directions               Int J Data Sci Anal           2022   [#Bahri2022automl]_           `[PDF] <https://www.researchgate.net/publication/358364044_AutoML_state_of_the_art_with_a_focus_on_anomaly_detection_challenges_and_research_directions>`_
Toward Unsupervised Outlier Model Selection                                                                   ICDM                          2022   [#Zhao2022ELECT]_             `[PDF] <https://arxiv.org/abs/2211.01834>`_, `[Code] <https://github.com/yzhao062/ELECT>`_
Automated Anomaly Detection via Curiosity-Guided Search and Self-Imitation Learning                           TNNLS                         2022   [#Li2020AutoOD]_              `[PDF] <https://arxiv.org/pdf/2006.11321.pdf>`_
Automatic Unsupervised Outlier Model Selection                                                                NeurIPS                       2021   [#Zhao2020Automating]_        `[PDF] <https://openreview.net/forum?id=KCd-3Pz8VjM>`_, `[Code] <https://github.com/yzhao062/MetaOD>`_
============================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================


4.5. Weakly-Supervised Methods
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

=================================================================================================  ============================  =====  =============================  ==============================================================================================================================================================================================
Paper Title                                                                                        Venue                         Year   Ref                            Materials
=================================================================================================  ============================  =====  =============================  ==============================================================================================================================================================================================
Weakly Supervised Anomaly Detection via Dual-Tailed Kernel                                         ICML                          2025   [#Durani2025Weakly]_           `[HTML] <https://proceedings.mlr.press/v267/durani25a.html>`_
NNG-Mix: Improving Semi-supervised Anomaly Detection with Pseudo-anomaly Generation                TNNLS                         2024   [#Dong2024NNGMix]_             `[PDF] <https://arxiv.org/abs/2311.11961>`_, `[Code] <https://github.com/donghao51/NNG-Mix>`_
ADMoE: Anomaly Detection with Mixture-of-Experts from Noisy Labels                                 AAAI                          2023   [#Zhao2023ADMoE]_              `[PDF] <https://arxiv.org/abs/2208.11290>`_
Feature Encoding With Autoencoders for Weakly Supervised Anomaly Detection                         TNNLS                         2021   [#Zhou2021Feature]_            `[PDF] <https://arxiv.org/pdf/2105.10500.pdf>`_, `[Code] <https://github.com/yj-zhou/Feature_Encoding_with_AutoEncoders_for_Weakly-supervised_Anomaly_Detection>`_
XGBOD: improving supervised outlier detection with unsupervised representation learning            IJCNN                         2018   [#Zhao2018Xgbod]_              `[PDF] <https://arxiv.org/abs/1912.00290>`_
=================================================================================================  ============================  =====  =============================  ==============================================================================================================================================================================================


4.6. Time Series Outlier Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

=====================================================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Paper Title                                                                                                                            Venue                         Year   Ref                           Materials
=====================================================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Formally Exploring Time-Series Anomaly Detection Evaluation Metrics                                                                    AISTATS                       2026   [#Wagner2026Formally]_        `[HTML] <https://proceedings.mlr.press/v300/wagner26a.html>`_
Complexity- and Statistics-Guided Anomaly Detection in Time Series Foundation Models                                                   ICLR                          2026   [#Kim2026Complexity]_         `[HTML] <https://proceedings.iclr.cc/paper_files/paper/2026/hash/d06768735ce7d11ade5baef7099b4e05-Abstract-Conference.html>`_
VUS: Effective and Efficient Accuracy Measures for Time-Series Anomaly Detection                                                       VLDB Journal                  2025   [#Boniol2025VUS]_             `[PDF] <https://arxiv.org/abs/2502.13318>`_, `[Code] <https://github.com/TheDatumOrg/VUS>`_
MSAD: A Deep Dive into Model Selection for Time series Anomaly Detection                                                               VLDB Journal                  2025   [#Sylligardos2025MSAD]_       `[PDF] <https://arxiv.org/abs/2510.26643>`_, `[Code] <https://github.com/sylligardos/MSADv2>`_
PATE: Proximity-Aware Time series anomaly Evaluation                                                                                   KDD                           2024   [#Ghorbani2024PATE]_          `[PDF] <https://arxiv.org/abs/2405.12096>`_, `[Code] <https://github.com/Raminghorbanii/PATE>`_
Drift doesn't matter: dynamic decomposition with diffusion reconstruction for unstable multivariate time series anomaly detection      NeurIPS                       2023   [#Wang2023Drift]_             `[PDF] <https://openreview.net/pdf?id=aW5bSuduF1>`_, `[Code] <https://github.com/ForestsKing/D3R>`_
Graph-Augmented Normalizing Flows for Anomaly Detection of Multiple Time Series                                                        ICLR                          2022   [#Dai2022Graph]_              `[PDF] <https://openreview.net/pdf?id=45L_dgP48Vd>`_, `[Code] <https://github.com/EnyanDai/GANF>`_
Revisiting Time Series Outlier Detection: Definitions and Benchmarks                                                                   NeurIPS                       2021   [#Lai2021Revisiting]_         `[PDF] <https://openreview.net/pdf?id=r8IvOsnHchr>`_, `[Code] <https://github.com/datamllab/tods/tree/benchmark>`_
Time-Series Anomaly Detection Service at Microsoft                                                                                     KDD                           2019   [#Ren2019Time]_               `[PDF] <https://arxiv.org/pdf/1906.03821.pdf>`_
Detecting spacecraft anomalies using lstms and nonparametric dynamic thresholding                                                      KDD                           2018   [#Hundman2018Detecting]_      `[PDF] <https://arxiv.org/pdf/1802.04431.pdf>`_, `[Code] <https://github.com/khundman/telemanom>`_
Outlier detection for temporal data: A survey                                                                                          TKDE                          2014   [#Gupta2014Outlier]_          `[PDF] <https://www.microsoft.com/en-us/research/wp-content/uploads/2014/01/gupta14_tkde.pdf>`_
=====================================================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================


4.7. Graph & Network Outlier Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

=================================================================================================  ==============================  =====  =============================  ==========================================================================================================================================================================
Paper Title                                                                                        Venue                           Year   Ref                            Materials
=================================================================================================  ==============================  =====  =============================  ==========================================================================================================================================================================
OwlEye: Zero-Shot Learner for Cross-Domain Graph Data Anomaly Detection                            ICLR                            2026   [#Zheng2026OwlEye]_            `[HTML] <https://proceedings.iclr.cc/paper_files/paper/2026/hash/387982dbf23d9975c7fc45813dd3dabc-Abstract-Conference.html>`_, `[Code] <https://github.com/zhenglecheng/ICLR-2026-OWLEYE>`_
Generalist Graph Anomaly Detection via Prototype-Based Distillation                                ICML                            2026   [#Xu2026Generalist]_           `[HTML] <https://proceedings.mlr.press/v306/xu26g.html>`_, `[Code] <https://github.com/yimingxu24/ProMoS>`_
DP-DGAD: A Generalist Dynamic Graph Anomaly Detector with Dynamic Prototypes                       WWW                             2026   [#Zheng2026DPDGAD]_            `[PDF] <https://arxiv.org/abs/2508.00664>`_, `[Code] <https://github.com/Jackmeory/WWW2026-DP-DGAD>`_
Association-Focused Path Aggregation for Graph Fraud Detection                                     NeurIPS                         2025   [#Qiu2025AssociationFocused]_  `[HTML] <https://proceedings.neurips.cc/paper_files/paper/2025/hash/09265e2568cf7a6ff47b506acbc2c6eb-Abstract-Conference.html>`_, `[Code] <https://github.com/horrible-dong/GPA>`_
UniGAD: Unifying Multi-level Graph Anomaly Detection                                               NeurIPS                         2024   [#Lin2024UniGAD]_              `[HTML] <https://proceedings.neurips.cc/paper_files/paper/2024/hash/f57de20ab7bb1540bcac55266ebb5401-Abstract-Conference.html>`_, `[Code] <https://github.com/lllyyq1121/UniGAD>`_
ARC: A Generalist Graph Anomaly Detector with In-Context Learning                                  NeurIPS                         2024   [#Liu2024ARC]_                 `[HTML] <https://proceedings.neurips.cc/paper_files/paper/2024/hash/5acb720a361eecb34ee62d356859d246-Abstract-Conference.html>`_, `[Code] <https://github.com/yixinliu233/ARC>`_
A Comprehensive Survey on Graph Anomaly Detection with Deep Learning                               TKDE                            2021   [#Ma2021A]_                    `[PDF] <https://arxiv.org/pdf/2106.07178.pdf>`_
Outlier Detection in Graphs: A Study on the Impact of Multiple Graph Models                        ComSIS                          2019   [#Campos2019Outlier]_          `[PDF] <http://www.comsis.org/pdf.php?id=wims-8671>`_
Graph based anomaly detection and description: a survey                                            DMKD                            2015   [#Akoglu2015Graph]_            `[PDF] <https://arxiv.org/pdf/1404.4679.pdf>`_
Anomaly detection in dynamic networks: a survey                                                    WIREs Computational Statistics  2015   [#Ranshous2015Anomaly]_        `[PDF] <https://onlinelibrary.wiley.com/doi/pdf/10.1002/wics.1347>`_
=================================================================================================  ==============================  =====  =============================  ==========================================================================================================================================================================


4.8. Image and Video Anomaly Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

==============================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Paper Title                                                                                                     Venue                         Year   Ref                           Materials
==============================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
The MVTec AD 2 Dataset: Advanced Scenarios for Unsupervised Anomaly Detection                                   IJCV                          2026   [#HecklerKram2026MVTec]_      `[PDF] <https://arxiv.org/abs/2503.21622>`_
Dinomaly: The Less Is More Philosophy in Multi-Class Unsupervised Anomaly Detection                             CVPR                          2025   [#Guo2025Dinomaly]_           `[PDF] <https://arxiv.org/abs/2405.14325>`_, `[Code] <https://github.com/guojiajeremy/Dinomaly>`_
AnomalyDINO: Boosting Patch-based Few-shot Anomaly Detection with DINOv2                                        WACV                          2025   [#Damm2025AnomalyDINO]_       `[PDF] <https://arxiv.org/abs/2405.14529>`_, `[Code] <https://github.com/dammsi/AnomalyDINO>`_
MedIAnomaly: A comparative study of anomaly detection in medical images                                         Medical Image Analysis        2025   [#Cai2025MedIAnomaly]_        `[PDF] <https://arxiv.org/abs/2404.04518>`_, `[Code] <https://github.com/caiyu6666/MedIAnomaly>`_
Real-IAD: A Real-World Multi-View Dataset for Benchmarking Versatile Industrial Anomaly Detection               CVPR                          2024   [#Wang2024RealIAD]_           `[PDF] <https://arxiv.org/abs/2403.12580>`_, `[Code] <https://github.com/Tencent/AnomalyDetection_Real-IAD>`_
MuSc: Zero-Shot Industrial Anomaly Classification and Segmentation with Mutual Scoring of the Unlabeled Images  ICLR                          2024   [#Li2024MuSc]_                `[PDF] <https://arxiv.org/abs/2401.16753>`_, `[Code] <https://github.com/xrli-U/MuSc>`_
Advancing Video Anomaly Detection: A Concise Review and a New Dataset                                           NeurIPS                       2024   [#Zhu2024Advancing]_          `[PDF] <https://arxiv.org/abs/2402.04857>`_, `[Code] <https://github.com/Tom-roujiang/MSAD>`_
Real3D-AD: A Dataset of Point Cloud Anomaly Detection                                                           NeurIPS                       2023   [#Liu2023Real3DAD]_           `[PDF] <https://arxiv.org/abs/2309.13226>`_, `[Code] <https://github.com/M-3LAB/Real3D-AD>`_
SPot-the-Difference Self-Supervised Pre-training for Anomaly Detection and Segmentation                         ECCV                          2022   [#Zou2022SPottheDifference]_  `[PDF] <https://arxiv.org/abs/2207.14315>`_, `[Code] <https://github.com/amazon-science/spot-diff>`_
Towards Total Recall in Industrial Anomaly Detection                                                            CVPR                          2022   [#Roth2022Total]_             `[PDF] <https://arxiv.org/abs/2106.08265>`_, `[Code] <https://github.com/amazon-science/patchcore-inspection>`_
A Unified Model for Multi-class Anomaly Detection                                                               NeurIPS                       2022   [#You2022Unified]_            `[PDF] <https://arxiv.org/abs/2206.03687>`_, `[Code] <https://github.com/zhiyuanyou/UniAD>`_
Weakly-supervised Video Anomaly Detection with Robust Temporal Feature Magnitude Learning                       ICCV                          2021   [#Tian2021Weaklysupervised]_  `[PDF] <https://arxiv.org/abs/2101.10030>`_, `[Code] <https://github.com/tianyu0207/RTFM>`_
Not only Look, but also Listen: Learning Multimodal Violence Detection under Weak Supervision                   ECCV                          2020   [#Wu2020Not]_                 `[PDF] <https://arxiv.org/abs/2007.04687>`_, `[Code] <https://github.com/Roc-Ng/XDVioDet>`_
MVTec AD — A Comprehensive Real-World Dataset for Unsupervised Anomaly Detection                                CVPR                          2019   [#Bergmann2019MVTec]_         `[PDF] <https://www.mvtec.com/fileadmin/Redaktion/mvtec.com/05_research_teaching/datasets/mvtec_ad.pdf>`_
==============================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================


4.9. Machine Learning Systems for Outlier Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This section summarizes a list of systems for outlier detection, which may
overlap with the section of tools and libraries.

=================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Paper Title                                                                                        Venue                         Year   Ref                           Materials
=================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
TOD: GPU-accelerated Outlier Detection via Tensor Operations                                       VLDB                          2023   [#Zhao2021TOD]_               `[PDF] <https://arxiv.org/pdf/2110.14007.pdf>`_, `[Code] <https://github.com/yzhao062/pytod>`_
SUOD: Accelerating Large-Scale Unsupervised Heterogeneous Outlier Detection                        MLSys                         2021   [#Zhao2021SUOD]_              `[PDF] <https://arxiv.org/pdf/2003.05731.pdf>`_, `[Code] <https://github.com/yzhao062/suod>`_
TODS: An Automated Time Series Outlier Detection System                                            AAAI Demo                     2021   [#Lai2021TODS]_               `[PDF] <https://arxiv.org/abs/2009.09822>`_, `[Code] <https://github.com/datamllab/tods>`_
PyOD: A Python Toolbox for Scalable Outlier Detection                                              JMLR                          2019   [#Zhao2019PYOD]_              `[PDF] <https://www.jmlr.org/papers/volume20/19-011/19-011.pdf>`_, `[Code] <https://github.com/yzhao062/pyod>`_
=================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================


4.10. Interpretability
^^^^^^^^^^^^^^^^^^^^^^

=================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Paper Title                                                                                        Venue                         Year   Ref                           Materials
=================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
DCFO: Density-Based Counterfactuals for Outliers                                                   KDD                           2026   [#Amico2026DCFO]_             `[PDF] <https://arxiv.org/abs/2512.10659>`_
A Survey on Explainable Anomaly Detection                                                          TKDD                          2023   [#Li2023XAD]_                 `[HTML] <https://dl.acm.org/doi/10.1145/3609333>`_
Explainable Contextual Anomaly Detection Using Quantile Regression Forests                         DMKD                          2023   [#Li2023QCAD]_                `[HTML] <https://link.springer.com/article/10.1007/s10618-023-00967-z>`_
A survey on outlier explanations                                                                   VLDB Journal                  2022   [#Panjei2022survey]_          `[HTML] <https://pmc.ncbi.nlm.nih.gov/articles/PMC8789379/>`_
Beyond Outlier Detection: Outlier Interpretation by Attention-Guided Triplet Deviation Network     WWW                           2021   [#Xu2021Beyond]_              `[PDF] <https://jiansonglei.github.io/files/21WWW.pdf>`_
Explainable Deep One-Class Classification                                                          ICLR                          2021   [#Liznerski2021Explainable]_  `[PDF] <https://arxiv.org/abs/2007.01760>`_, `[Code] <https://github.com/liznerski/fcdd>`_
Sequential Feature Explanations for Anomaly Detection                                              TKDD                          2019   [#Siddiqui2019Sequential]_    `[HTML] <https://dl.acm.org/citation.cfm?id=3230666>`_
Explaining Anomalies in Groups with Characterizing Subspace Rules                                  DMKD                          2018   [#Macha2018Explaining]_       `[PDF] <https://arxiv.org/abs/1708.05929>`_
Beyond Outlier Detection: LookOut for Pictorial Explanation                                        ECML-PKDD                     2018   [#Gupta2018Beyond]_           `[HTML] <https://research.snap.com/publications/beyond-outlier-detection-lookout-for-pictorial-explanation.html>`_
Contextual outlier interpretation                                                                  IJCAI                         2018   [#Liu2018Contextual]_         `[PDF] <https://arxiv.org/pdf/1711.10589.pdf>`_
Mining multidimensional contextual outliers from categorical relational data                       IDA                           2015   [#Tang2015Mining]_            `[PDF] <http://www.cs.sfu.ca/~jpei/publications/Contextual%20outliers.pdf>`_
Discriminative features for identifying and interpreting outliers                                  ICDE                          2014   [#Dang2014Discriminative]_    `[PDF] <https://ieeexplore.ieee.org/abstract/document/6816642>`_
=================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================


4.11. Outlier Detection in Evolving Data
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

==================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Paper Title                                                                                         Venue                         Year   Ref                           Materials
==================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
SEAD: Unsupervised Ensemble of Streaming Anomaly Detectors                                          ICML                          2025   [#Shah2025SEAD]_              `[HTML] <https://proceedings.mlr.press/v267/shah25c.html>`_
Online Isolation Forest                                                                             ICML                          2024   [#Leveni2024Online]_          `[HTML] <https://proceedings.mlr.press/v235/leveni24a.html>`_, `[Code] <https://github.com/ineveLoppiliF/Online-Isolation-Forest>`_
Adaptive Model Pooling for Online Deep Anomaly Detection from a Complex Evolving Data Stream        KDD                           2022   [#Yoon2022ARCUS]_             `[PDF] <https://dl.acm.org/doi/pdf/10.1145/3534678.3539348>`_, `[Github] <https://github.com/kaist-dmlab/ARCUS>`_, `[Slide] <https://drive.google.com/file/d/1JhrnEj1vScqGy69cfNUpfTjQYZh-vj_D/view>`_
Multiple Dynamic Outlier-Detection from a Data Stream by Exploiting Duality of Data and Queries     SIGMOD                        2021   [#Yoon2021MDUAL]_             `[PDF] <https://dl.acm.org/doi/pdf/10.1145/3448016.3452810>`_, `[Github] <https://github.com/kaist-dmlab/MDUAL>`_, `[Slide] <https://drive.google.com/file/d/1wmkkKCAcF9Dk8Wg49WnJF4U--lbtWy9J/view>`_
MIDAS: Microcluster-Based Detector of Anomalies in Edge Streams                                     AAAI                          2020   [#Bhatia2020MIDAS]_           `[PDF] <https://arxiv.org/abs/1911.04464>`_, `[Github] <https://github.com/bhatiasiddharth/MIDAS>`_
Ultrafast Local Outlier Detection from a Data Stream with Stationary Region Skipping                KDD                           2020   [#Yoon2020STARE]_             `[PDF] <https://dl.acm.org/doi/pdf/10.1145/3394486.3403171>`_, `[Github] <https://github.com/kaist-dmlab/STARE>`_, `[Slide] <https://drive.google.com/file/d/11y7Gs703SKJBkPZ4nKKgua__dHXXMbkV/view?usp=sharing>`_
NETS: Extremely Fast Outlier Detection from a Data Stream via Set-Based Processing                  VLDB                          2019   [#Yoon2019NETS]_              `[PDF] <http://www.vldb.org/pvldb/vol12/p1303-yoon.pdf>`_, `[Github] <https://github.com/kaist-dmlab/NETS>`_
A Survey on Anomaly detection in Evolving Data: [with Application to Forest Fire Risk Prediction]   SIGKDD Explorations           2018   [#Salehi2018A]_               `[PDF] <http://www.kdd.org/exploration_files/20-1-Article2.pdf>`_
xStream: Outlier Detection in Feature-Evolving Data Streams                                         SIGKDD                        2018   [#Manzoor2018Outlier]_        `[HTML] <https://doi.org/10.1145/3219819.3220107>`_, `[Github] <https://cmuxstream.github.io/>`_
Unsupervised real-time anomaly detection for streaming data                                         Neurocomputing                2017   [#Ahmad2017Unsupervised]_     `[PDF] <https://www.researchgate.net/publication/317325599_Unsupervised_real-time_anomaly_detection_for_streaming_data>`_
Evaluating Real-Time Anomaly Detection Algorithms--The Numenta Anomaly Benchmark                    ICMLA                         2015   [#Lavin2015Evaluating]_       `[PDF] <https://arxiv.org/pdf/1510.03336.pdf>`_, `[Github] <https://github.com/numenta/NAB>`_
==================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================


4.12. Emerging and Interesting Topics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

=================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Paper Title                                                                                        Venue                         Year   Ref                           Materials
=================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
AD-LLM: Benchmarking Large Language Models for Anomaly Detection                                   ACL Findings                  2025   [#Yang2024ADLLM]_             `[PDF] <https://arxiv.org/abs/2412.11142>`_, `[Code] <https://github.com/USC-FORTIS/AD-LLM>`_
Robust Conformal Outlier Detection under Contaminated Reference Data                               ICML                          2025   [#Bashari2025Robust]_         `[PDF] <https://arxiv.org/abs/2502.04807>`_, `[Code] <https://github.com/Meshiba/robust-conformal-od>`_
Testing for Outliers with Conformal p-values                                                       Annals of Statistics          2023   [#Bates2023Testing]_          `[PDF] <https://arxiv.org/abs/2104.08279>`_, `[Code] <https://github.com/msesia/conditional-conformal-pvalues>`_
Latent Outlier Exposure for Anomaly Detection with Contaminated Data                               ICML                          2022   [#Qiu2022Latent]_             `[PDF] <https://arxiv.org/abs/2202.08088>`_, `[Code] <https://github.com/boschresearch/LatentOE-AD>`_
SSD: A Unified Framework for Self-Supervised Outlier Detection                                     ICLR                          2021   [#Sehwag2021SSD]_             `[PDF] <https://openreview.net/pdf?id=v5gjXpmR8J>`_, `[Code] <https://github.com/inspire-group/SSD>`_
Real-World Anomaly Detection by using Digital Twin Systems and Weakly-Supervised Learning          IEEE Trans. Ind. Informat.    2020   [#Castellani2020Siamese]_     `[PDF] <https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=9179030>`_
Clustering with Outlier Removal                                                                    TKDE                          2019   [#Liu2018Clustering]_         `[PDF] <https://arxiv.org/pdf/1801.01899.pdf>`_
=================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================


4.13. Outlier Detection Applications
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

========================  ======================================================================================================================  ==============================  =====  ============================  ==========================================================================================================================================================================
Field                     Paper Title                                                                                                             Venue                           Year   Ref                           Materials
========================  ======================================================================================================================  ==============================  =====  ============================  ==========================================================================================================================================================================
**Security**              CAShift: Benchmarking Log-Based Cloud Attack Detection under Normality Shift                                            FSE                             2025   [#Yu2025CAShift]_             `[PDF] <https://arxiv.org/abs/2504.09115>`_, `[Code] <https://github.com/fish98/CAShift>`_
**Security**              Sometimes Simpler is Better: A Comprehensive Analysis of State-of-the-Art Provenance-Based Intrusion Detection Systems  USENIX Security                 2025   [#Bilot2025Sometimes]_        `[PDF] <https://www.usenix.org/system/files/usenixsecurity25-bilot.pdf>`_, `[Code] <https://github.com/ubc-provenance/PIDSMaker>`_
**Security**              A survey of distance and similarity measures used within network intrusion anomaly detection                            IEEE Commun. Surv. Tutor.       2015   [#WellerFahy2015A]_           `[PDF] <https://ieeexplore.ieee.org/stamp/stamp.jsp?arnumber=6853338>`_
**Security**              Anomaly-based network intrusion detection: Techniques, systems and challenges                                           Computers & Security            2009   [#GarciaTeodoro2009Anomaly]_  `[PDF] <https://www2.cs.uh.edu/~acl/cs6397/Doc/2009-Elsevier-Anomaly-based%20network%20intrusion%20detection.pdf>`_
**Finance**               A survey of anomaly detection techniques in financial domain                                                            Future Gener Comput Syst        2016   [#Ahmed2016A]_                `[PDF] <https://www.sciencedirect.com/science/article/abs/pii/S0167739X15000023>`_
**Traffic**               Outlier Detection in Urban Traffic Data                                                                                 WIMS                            2018   [#Djenouri2018Outlier]_       `[PDF] <http://dss.sdu.dk/assets/fpd-lof/outlier-detection-urban.pdf>`_
**Social Media**          A survey on social media anomaly detection                                                                              SIGKDD Explorations             2016   [#Yu2016A]_                   `[PDF] <https://arxiv.org/pdf/1601.01102.pdf>`_
**Social Media**          GLAD: group anomaly detection in social media analysis                                                                  TKDD                            2015   [#Yu2015Glad]_                `[PDF] <https://arxiv.org/pdf/1410.1940.pdf>`_
**Machine Failure**       Detecting the Onset of Machine Failure Using Anomaly Detection Methods                                                  DAWAK                           2019   [#Riazi2019Detecting]_        `[PDF] <https://webdocs.cs.ualberta.ca/~zaiane/postscript/DAWAK19.pdf>`_
**Video Surveillance**    AnomalyNet: An anomaly detection network for video surveillance                                                         TIFS                            2019   [#Zhou2019AnomalyNet]_        `[IEEE] <https://ieeexplore.ieee.org/document/8649753>`_, `Code <https://github.com/joeyzhouty/AnomalyNet>`_
**Logs**                  A Critical Review of Common Log Data Sets Used for Evaluation of Sequence-based Anomaly Detection Techniques            FSE                             2024   [#Landauer2024Critical]_      `[PDF] <https://arxiv.org/abs/2309.02854>`_, `[Code] <https://github.com/ait-aecid/anomaly-detection-log-datasets>`_
**Logs**                  Try with Simpler -- An Evaluation of Improved Principal Component Analysis in Log-based Anomaly Detection               TOSEM                           2024   [#Yang2024Try]_               `[PDF] <https://arxiv.org/abs/2308.12612>`_, `[Code] <https://github.com/LeonYang95/SemPCA>`_
**Logs**                  Impact of Log Parsing on Deep Learning-Based Anomaly Detection                                                          Empirical Software Engineering  2024   [#Khan2024Impact]_            `[PDF] <https://arxiv.org/abs/2305.15897>`_
**Healthcare**            Deep unsupervised anomaly detection in structural brain MRI: large-scale benchmarking and bias analysis                 npj Digital Medicine            2026   [#Frotscher2026Deep]_         `[PDF] <https://arxiv.org/abs/2512.01534>`_, `[Code] <https://github.com/AlexanderFrotscher/UAD-IMAG>`_
**Physics**               Machine Learning for Anomaly Detection in Particle Physics                                                              Reviews in Physics              2024   [#Belis2024Machine]_          `[PDF] <https://arxiv.org/abs/2312.14190>`_
========================  ======================================================================================================================  ==============================  =====  ============================  ==========================================================================================================================================================================


4.14. Outlier Detection in Other fields
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

==============  =================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Field           Paper Title                                                                                        Venue                         Year   Ref                           Materials
==============  =================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
**Text**        Text-ADBench: Text Anomaly Detection Benchmark Based on LLM Embeddings                             TNNLS                         2026   [#Xiao2026TextADBench]_       `[PDF] <https://arxiv.org/abs/2507.12295>`_, `[Code] <https://github.com/jicongfan/Text-Anomaly-Detection-Benchmark>`_
**Text**        From Zero to Hero: Cold-Start Anomaly Detection                                                    ACL Findings                  2024   [#Reiss2024From]_             `[PDF] <https://arxiv.org/abs/2405.20341>`_, `[Code] <https://github.com/talreiss/ColdFusion>`_
**Text**        Outlier detection for text data                                                                    SDM                           2017   [#Kannan2017Outlier]_         `[PDF] <https://epubs.siam.org/doi/pdf/10.1137/1.9781611974973.55>`_
==============  =================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================


4.15. Fairness and Bias in Outlier Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

=================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Paper Title                                                                                        Venue                         Year   Ref                           Materials
=================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Fairness-aware Anomaly Detection via Fair Projection                                               NeurIPS                       2025   [#Xiao2025Fairnessaware]_     `[PDF] <https://arxiv.org/abs/2505.11132>`_
FAIROD: Fairness-aware Outlier Detection                                                           AIES                          2021   [#Shekhar2021FAIROD]_         `[PDF] <https://arxiv.org/pdf/2012.03063.pdf>`_
A Framework for Determining the Fairness of Outlier Detection                                      ECAI                          2020   [#Davidson2020A]_             `[PDF] <https://web.cs.ucdavis.edu/~davidson/Publications/TR.pdf>`_
=================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================


4.16. Active Anomaly Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

==========================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Paper Title                                                                                                 Venue                         Year   Ref                           Materials
==========================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Effectiveness of Tree-based Ensembles for Anomaly Discovery: Insights, Batch and Streaming Active Learning  JAIR                          2024   [#Das2019Active]_             `[PDF] <https://arxiv.org/pdf/1901.08930.pdf>`_
Deep Anomaly Detection under Labeling Budget Constraints                                                    ICML                          2023   [#Li2023Deep]_                `[PDF] <https://arxiv.org/abs/2302.07832>`_, `[Code] <https://github.com/aodongli/Active-SOEL>`_
Meta-AAD: Active Anomaly Detection with Deep Reinforcement Learning                                         ICDM                          2020   [#Zha2020Meta]_               `[PDF] <https://arxiv.org/pdf/2009.07415.pdf>`_
A3: Activation Anomaly Analysis                                                                             ECML-PKDD                     2020   [#Sperl2021A3]_               `[PDF] <https://arxiv.org/pdf/2003.01801>`_, `[Code] <https://github.com/Fraunhofer-AISEC/A3>`_
Outlier detection by active learning                                                                        SIGKDD                        2006   [#Abe2006Outlier]_            `[PDF] <https://www.researchgate.net/profile/Naoki_Abe2/publication/221653343_Outlier_detection_by_active_learning/links/5441464a0cf2e6f0c0f60abb.pdf>`_
Active learning for anomaly and rare-category detection                                                     NeurIPS                       2005   [#Pelleg2005Active]_          `[PDF] <http://papers.nips.cc/paper/2554-active-learning-for-anomaly-and-rare-category-detection.pdf>`_
==========================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================


4.17. Interactive Outlier Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

=================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Paper Title                                                                                        Venue                         Year   Ref                           Materials
=================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Learning On-the-Job to Re-rank Anomalies from Top-1 Feedback                                       SDM                           2019   [#Lamba2019Learning]_         `[PDF] <https://epubs.siam.org/doi/pdf/10.1137/1.9781611975673.69>`_
Interactive anomaly detection on attributed networks                                               WSDM                          2019   [#Ding2019Interactive]_       `[PDF] <http://www.public.asu.edu/~jundongl/paper/WSDM19_GraphUCB.pdf>`_
eX2: a framework for interactive anomaly detection                                                 IUI Workshop                  2019   [#Arnaldo2019ex2]_            `[PDF] <http://ceur-ws.org/Vol-2327/IUI19WS-ESIDA-2.pdf>`_
Tripartite Active Learning for Interactive Anomaly Discovery                                       IEEE Access                   2019   [#Zhu2019Tripartite]_         `[PDF] <https://ieeexplore.ieee.org/stamp/stamp.jsp?arnumber=8707963>`_
=================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================


4.18. Isolation-Based Methods
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

=================================================================================================  ============================  =====  =============================  ==============================================================================================================================================================================================
Paper Title                                                                                        Venue                         Year   Ref                            Materials
=================================================================================================  ============================  =====  =============================  ==============================================================================================================================================================================================
Theoretical Investigation on Inductive Bias of Isolation Forest                                    ICML                          2026   [#Zheng2026Theoretical]_       `[PDF] <https://arxiv.org/abs/2505.12825>`_
Deep Isolation Forest for Anomaly Detection                                                        TKDE                          2023   [#Xu2023Deep]_                 `[PDF] <https://arxiv.org/abs/2206.06602>`_, `[Code] <https://github.com/xuhongzuo/deep-iforest>`_
OptIForest: Optimal Isolation Forest for Anomaly Detection                                         IJCAI                         2023   [#Xiang2023OptIForest]_        `[PDF] <https://arxiv.org/abs/2306.12703>`_, `[Code] <https://github.com/xiagll/OptIForest>`_
Isolation Distributional Kernel: A New Tool for Kernel based Anomaly Detection                     KDD                           2020   [#Ting2020Isolation]_          `[PDF] <https://arxiv.org/pdf/2009.12196.pdf>`_, `[Code] <https://github.com/IsolationKernel/Codes/tree/main/IDK>`_
Extended Isolation Forest                                                                          TKDE                          2019   [#Hariri2019Extended]_         `[PDF] <https://arxiv.org/pdf/1811.02141.pdf>`_, `[Code] <https://github.com/sahandha/eif>`_
Isolation‐based anomaly detection using nearest‐neighbor ensembles                                 Computational Intelligence    2018   [#Bandaragoda2018Isolation]_   `[PDF] <https://www.researchgate.net/publication/322359651_Isolation-based_anomaly_detection_using_nearest-neighbor_ensembles_iNNE>`_, `[Code] <https://github.com/zhuye88/iNNE>`_
Isolation forest                                                                                   ICDM                          2008   [#Liu2008Isolation]_           `[PDF] <https://cs.nju.edu.cn/zhouzh/zhouzh.files/publication/icdm08b.pdf>`_
=================================================================================================  ============================  =====  =============================  ==============================================================================================================================================================================================


4.19. Representation Learning in Outlier Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

==================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Paper Title                                                                                         Venue                         Year   Ref                           Materials
==================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
MCM: Masked Cell Modeling for Anomaly Detection in Tabular Data                                     ICLR                          2024   [#Yin2024MCM]_                `[HTML] <https://proceedings.iclr.cc/paper_files/paper/2024/hash/13ec20547d2b1ff3a3a7a7c68a28e742-Abstract-Conference.html>`_, `[Code] <https://github.com/JXYin24/MCM>`_
Beyond Individual Input for Deep Anomaly Detection on Tabular Data                                  ICML                          2024   [#Thimonier2024Beyond]_       `[HTML] <https://proceedings.mlr.press/v235/thimonier24a.html>`_, `[Code] <https://github.com/hugothimonier/NPT-AD>`_
Learning Representations of Ultrahigh-dimensional Data for Random Distance-based Outlier Detection  SIGKDD                        2018   [#Pang2018Learning]_          `[PDF] <https://arxiv.org/pdf/1806.04808.pdf>`_
XGBOD: improving supervised outlier detection with unsupervised representation learning             IJCNN                         2018   [#Zhao2018Xgbod]_             `[PDF] <https://arxiv.org/abs/1912.00290>`_
Learning representations for outlier detection on a budget                                          Preprint                      2015   [#Micenkova2015Learning]_     `[PDF] <https://arxiv.org/pdf/1507.08104.pdf>`_
==================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================


4.20. Outlier Ensembles
^^^^^^^^^^^^^^^^^^^^^^^

=====================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Paper Title                                                                                            Venue                         Year   Ref                           Materials
=====================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Adaptive Model Pooling for Online Deep Anomaly Detection from a Complex Evolving Data Stream           KDD                           2022   [#Yoon2022ARCUS]_             `[PDF] <https://dl.acm.org/doi/pdf/10.1145/3534678.3539348>`_, `[Github] <https://github.com/kaist-dmlab/ARCUS>`_, `[Slide] <https://drive.google.com/file/d/1JhrnEj1vScqGy69cfNUpfTjQYZh-vj_D/view>`_
Hyperparameter Sensitivity in Deep Outlier Detection: Analysis and a Scalable Hyper-Ensemble Solution  NeurIPS                       2022   [#Ding2022Hyperparameter]_    `[PDF] <https://arxiv.org/abs/2206.07647>`_, `[Code] <https://github.com/xyvivian/ROBOD>`_
LSCP: Locally selective combination in parallel outlier ensembles                                      SDM                           2019   [#Zhao2019LSCP]_              `[PDF] <https://epubs.siam.org/doi/pdf/10.1137/1.9781611975673.66>`_
An Unsupervised Boosting Strategy for Outlier Detection Ensembles                                      PAKDD                         2018   [#Campos2018An]_              `[HTML] <https://link.springer.com/chapter/10.1007/978-3-319-93034-3_45>`_
Ensembles for unsupervised outlier detection: challenges and research questions a position paper       SIGKDD Explorations           2014   [#Zimek2014Ensembles]_        `[PDF] <http://www.kdd.org/exploration_files/V15-01-02-Zimek.pdf>`_
Outlier ensembles: position paper                                                                      SIGKDD Explorations           2013   [#Aggarwal2013Outlier]_       `[PDF] <https://pdfs.semanticscholar.org/841e/ce7c3812bbf799c99c84c064bbcf77916ba9.pdf>`_
=====================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================


4.21. High-dimensional & Subspace Outliers
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

==================================================================================================  ============================  =====  ==================================  =======================================================================================================================================================================================================
Paper Title                                                                                         Venue                         Year   Ref                                 Materials
==================================================================================================  ============================  =====  ==================================  =======================================================================================================================================================================================================
Adversarial Subspace Generation for Outlier Detection in High-Dimensional Data                      TMLR                          2025   [#CribeiroRamallo2025Adversarial]_  `[PDF] <https://arxiv.org/abs/2504.07522>`_, `[Code] <https://github.com/jcribeiro98/V-GAN>`_
Learning Representations of Ultrahigh-dimensional Data for Random Distance-based Outlier Detection  SIGKDD                        2018   [#Pang2018Learning]_                `[PDF] <https://arxiv.org/pdf/1806.04808.pdf>`_
Reverse Nearest Neighbors in Unsupervised Distance-Based Outlier Detection                          TKDE                          2015   [#Radovanovic2015Reverse]_          `[PDF] <https://ieeexplore.ieee.org/document/6948273>`_, `[SLIDES] <https://pdfs.semanticscholar.org/c8aa/832362422418287ff56793c780b425afa93f.pdf>`_
Outlier detection for high-dimensional data                                                         Biometrika                    2015   [#Ro2015Outlier]_                   `[HTML] <https://doi.org/10.1093/biomet/asv021>`_
A survey on unsupervised outlier detection in high-dimensional numerical data                       Stat Anal Data Min            2012   [#Zimek2012A]_                      `[HTML] <https://onlinelibrary.wiley.com/doi/abs/10.1002/sam.11161>`_
==================================================================================================  ============================  =====  ==================================  =======================================================================================================================================================================================================


4.22. Feature Selection in Outlier Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

================================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Paper Title                                                                                                       Venue                         Year   Ref                           Materials
================================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================
Learning homophily couplings from non-iid data for joint feature selection and noise-resilient outlier detection  IJCAI                         2017   [#Pang2017Learning]_          `[PDF] <https://www.ijcai.org/proceedings/2017/0360.pdf>`_
Unsupervised feature selection for outlier detection by modelling hierarchical value-feature couplings            ICDM                          2016   [#Pang2016Unsupervised]_      `[PDF] <https://opus.lib.uts.edu.au/bitstream/10453/107356/4/DSFS_ICDM2016.pdf>`_
================================================================================================================  ============================  =====  ============================  ==========================================================================================================================================================================


----

5. Key Conferences/Workshops/Journals
-------------------------------------

5.1. Conferences & Workshops
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Key data mining conference **deadlines**, **historical acceptance rates**, and more
can be found `data-mining-conferences <https://github.com/yzhao062/data-mining-conferences>`_.


`ACM International Conference on Knowledge Discovery and Data Mining (SIGKDD) <http://www.kdd.org/conferences>`_. **Note**: SIGKDD usually has an Outlier Detection Workshop (ODD), see `ODD 2021 <https://oddworkshop.github.io/>`_.

`ACM International Conference on Management of Data (SIGMOD) <https://sigmod.org/>`_

`The Web Conference (WWW) <https://thewebconf.org/>`_

`IEEE International Conference on Data Mining (ICDM) <https://icdm2026.neu.edu.cn/>`_

`SIAM International Conference on Data Mining (SDM) <https://www.siam.org/conferences-events/siam-conferences/sdm26/>`_

`IEEE International Conference on Data Engineering (ICDE) <https://ieee-icde.org/>`_

`ACM International Conference on Information and Knowledge Management (CIKM) <http://www.cikmconference.org/>`_

`ACM International Conference on Web Search and Data Mining (WSDM) <https://www.wsdm-conference.org/>`_

`The European Conference on Machine Learning and Principles and Practice of Knowledge Discovery in Databases (ECML-PKDD) <https://ecmlpkdd.org/>`_

`The Pacific-Asia Conference on Knowledge Discovery and Data Mining (PAKDD) <https://pakdd.org/>`_


5.2. Journals
^^^^^^^^^^^^^

`ACM Transactions on Knowledge Discovery from Data (TKDD) <https://tkdd.acm.org/>`_

`IEEE Transactions on Knowledge and Data Engineering (TKDE) <https://www.computer.org/web/tkde>`_

`ACM SIGKDD Explorations Newsletter <http://www.kdd.org/explorations>`_

`Data Mining and Knowledge Discovery <https://link.springer.com/journal/10618>`_

`Knowledge and Information Systems (KAIS) <https://link.springer.com/journal/10115>`_


----

References
----------

.. [#Abe2006Outlier] Abe, N., Zadrozny, B. and Langford, J., 2006, August. Outlier detection by active learning. In *Proceedings of the 12th ACM SIGKDD international conference on Knowledge discovery and data mining*, pp. 504-509, ACM.

.. [#Aggarwal2013Outlier] Aggarwal, C.C., 2013. Outlier ensembles: position paper. *ACM SIGKDD Explorations Newsletter*\ , 14(2), pp.49-58.

.. [#Ahmed2016A] Ahmed, M., Mahmood, A.N. and Islam, M.R., 2016. A survey of anomaly detection techniques in financial domain. *Future Generation Computer Systems*\ , 55, pp.278-288.

.. [#Ahmad2017Unsupervised] Ahmad, S., Lavin, A., Purdy, S. and Agha, Z., 2017. Unsupervised real-time anomaly detection for streaming data. *Neurocomputing*, 262, pp.134-147.

.. [#Akoglu2015Graph] Akoglu, L., Tong, H. and Koutra, D., 2015. Graph based anomaly detection and description: a survey. *Data Mining and Knowledge Discovery*\ , 29(3), pp.626-688.

.. [#Amico2026DCFO] Amico, T., Matthews, P., Krieger, L., Zimek, A. and Assent, I., 2026. DCFO: Density-Based Counterfactuals for Outliers. *KDD*.

.. [#Ammar2026Foundation] Ammar, M.B., Mendoza, A., Belkhir, N., Manzanera, A. and Franchi, G., 2026. Foundation Models and Transformers for Anomaly Detection: A Survey. *Information Fusion*.

.. [#Angiulli2002Fast] Angiulli, F. and Pizzuti, C., 2002, August. Fast outlier detection in high dimensional spaces. In *European Conference on Principles of Data Mining and Knowledge Discovery*, pp. 15-27.

.. [#Arnaldo2019ex2] Arnaldo, I., Veeramachaneni, K. and Lam, M., 2019. ex2: a framework for interactive anomaly detection. In *ACM IUI Workshop on Exploratory Search and Interactive Data Analytics (ESIDA)*.

.. [#Bahri2022automl] Bahri, M., Salutari, F., Putina, A. et al. AutoML: state of the art with a focus on anomaly detection, challenges, and research directions. *International Journal of Data Science and Analytics*  (2022).

.. [#Bandaragoda2018Isolation] Bandaragoda, Tharindu R., Kai Ming Ting, David Albrecht, Fei Tony Liu, Ye Zhu, and Jonathan R. Wells. "Isolation‐based anomaly detection using nearest‐neighbor ensembles." *Computational Intelligence* 34, no. 4 (2018): 968-998.

.. [#Barke2026AgentRx] Barke, S., Goyal, A., Khare, A., Singh, A., Nath, S. and Bansal, C., 2026. AgentRx: Diagnosing AI Agent Failures from Execution Trajectories. *EMNLP Findings*.

.. [#Bashari2025Robust] Bashari, M., Sesia, M. and Romano, Y., 2025. Robust Conformal Outlier Detection under Contaminated Reference Data. *ICML*.

.. [#Bates2023Testing] Bates, S., Candès, E., Lei, L., Romano, Y. and Sesia, M., 2023. Testing for Outliers with Conformal p-values. *Annals of Statistics*.

.. [#Belis2024Machine] Belis, V., Odagiu, P. and Årrestad, T.K., 2024. Machine Learning for Anomaly Detection in Particle Physics. *Reviews in Physics*.

.. [#Bergmann2019MVTec] Bergmann, P., Fauser, M., Sattlegger, D. and Steger, C., 2019. MVTec AD — A Comprehensive Real-World Dataset for Unsupervised Anomaly Detection. *CVPR*.

.. [#Bhatia2020MIDAS] Bhatia, S., Hooi, B., Yoon, M., Shin, K. and Faloutsos. C., 2020. MIDAS: Microcluster-Based Detector of Anomalies in Edge Streams. In *AAAI Conference on Artificial Intelligence (AAAI)*.

.. [#Bilot2025Sometimes] Bilot, T., Jiang, B., Li, Z., El Madhoun, N., Al Agha, K., Zouaoui, A. and Pasquier, T., 2025. Sometimes Simpler is Better: A Comprehensive Analysis of State-of-the-Art Provenance-Based Intrusion Detection Systems. *USENIX Security*.

.. [#BlazquezGarcia2021review] Blázquez-García, A., Conde, A., Mori, U. and Lozano, J.A., 2021. A review on outlier/anomaly detection in time series data. *ACM Computing Surveys*.

.. [#Boniol2025VUS] Boniol, P., Krishna, A.K., Bruel, M., Liu, Q., Huang, M., Palpanas, T., Tsay, R.S., Elmore, A., Franklin, M.J. and Paparrizos, J., 2025. VUS: Effective and Efficient Accuracy Measures for Time-Series Anomaly Detection. *VLDB Journal*.

.. [#Braei2020Anomaly] Braei, M. and Wagner, S., 2020. Anomaly detection in univariate time-series: A survey on the state-of-the-art. arXiv preprint arXiv:2004.00433.

.. [#Breunig2000LOF] Breunig, M.M., Kriegel, H.P., Ng, R.T. and Sander, J., 2000, May. LOF: identifying density-based local outliers. *ACM SIGMOD Record*\ , 29(2), pp. 93-104.

.. [#Bulusu2020Deep] Bulusu, S., Kailkhura, B., Li, B., Varshney, P.K. and Song, D., 2020. Anomalous Example Detection in Deep Learning: A Survey. *IEEE Access*, 8.

.. [#Cai2025MedIAnomaly] Cai, Y., Zhang, W., Chen, H. and Cheng, K.T., 2025. MedIAnomaly: A comparative study of anomaly detection in medical images. *Medical Image Analysis*.

.. [#Campos2016On] Campos, G.O., Zimek, A., Sander, J., Campello, R.J., Micenková, B., Schubert, E., Assent, I. and Houle, M.E., 2016. On the evaluation of unsupervised outlier detection: measures, datasets, and an empirical study. *Data Mining and Knowledge Discovery*\ , 30(4), pp.891-927.

.. [#Campos2018An] Campos, G.O., Zimek, A. and Meira, W., 2018, June. An Unsupervised Boosting Strategy for Outlier Detection Ensembles. In *Pacific-Asia Conference on Knowledge Discovery and Data Mining (pp. 564-576)*. Springer, Cham.

.. [#Campos2019Outlier] Campos, G.O., Moreira, E., Meira Jr, W. and Zimek, A., 2019. Outlier Detection in Graphs: A Study on the Impact of Multiple Graph Models. *Computer Science & Information Systems*, 16(2).

.. [#Castellani2020Siamese] Castellani, A., Schmitt, S., Squartini, S., 2020. Real-World Anomaly Detection by using Digital Twin Systems and Weakly-Supervised Learning. In *IEEE Transactions on Industrial Informatics*.

.. [#Chalapathy2019Deep] Chalapathy, R. and Chawla, S., 2019. Deep learning for anomaly detection: A survey. arXiv preprint arXiv:1901.03407.

.. [#Chandola2009Anomaly] Chandola, V., Banerjee, A. and Kumar, V., 2009. Anomaly detection: A survey. *ACM computing surveys* , 41(3), p.15.

.. [#Chen2017Outlier] Chen, J., Sathe, S., Aggarwal, C. and Turaga, D., 2017, June. Outlier detection with autoencoder ensembles. *SIAM International Conference on Data Mining*, pp. 90-98. Society for Industrial and Applied Mathematics.

.. [#Chen2025PyOD2] Chen, S., Qian, Z., Siu, W., Hu, X., Li, J., Li, S., Qin, Y., Yang, T., Xiao, Z., Ye, W., et al., 2025. PyOD 2: A Python Library for Outlier Detection with LLM-powered Model Selection. *WWW Demo*.

.. [#CribeiroRamallo2025Adversarial] Cribeiro-Ramallo, J., Matteucci, F., Enciu, P., Jenke, A., Arzamasov, V., Strufe, T. and Böhm, K., 2025. Adversarial Subspace Generation for Outlier Detection in High-Dimensional Data. *Transactions on Machine Learning Research*.

.. [#Dai2022Graph] Dai, E. and Chen, J., 2022. Graph-Augmented Normalizing Flows for Anomaly Detection of Multiple Time Series. International Conference on Learning Representations (ICLR).

.. [#Damm2025AnomalyDINO] Damm, S., Laszkiewicz, M., Lederer, J. and Fischer, A., 2025. AnomalyDINO: Boosting Patch-based Few-shot Anomaly Detection with DINOv2. *WACV*.

.. [#Dang2014Discriminative] Dang, X.H., Assent, I., Ng, R.T., Zimek, A. and Schubert, E., 2014, March. Discriminative features for identifying and interpreting outliers. In *International Conference on Data Engineering (ICDE)*. IEEE.

.. [#Darban2024Deep] Zamanzadeh Darban, Z., Webb, G.I., Pan, S., Aggarwal, C.C. and Salehi, M., 2024. Deep Learning for Time Series Anomaly Detection: A Survey. *ACM Computing Surveys*.

.. [#Das2019Active] Das, S., Islam, M.R., Jayakodi, N.K. and Doppa, J.R., 2024. Effectiveness of Tree-based Ensembles for Anomaly Discovery: Insights, Batch and Streaming Active Learning. *Journal of Artificial Intelligence Research*, 80.

.. [#Davidson2020A] Davidson, I. and Ravi, S.S., 2020. A framework for determining the fairness of outlier detection. In Proceedings of the 24th European Conference on Artificial Intelligence (ECAI2020) (Vol. 2029).

.. [#Ding2019Interactive] Ding, K., Li, J. and Liu, H., 2019, January. Interactive anomaly detection on attributed networks. In *Proceedings of the Twelfth ACM International Conference on Web Search and Data Mining*, pp. 357-365. ACM.

.. [#Ding2022Hyperparameter] Ding, X., Zhao, L. and Akoglu, L., 2022. Hyperparameter Sensitivity in Deep Outlier Detection: Analysis and a Scalable Hyper-Ensemble Solution. *NeurIPS*.

.. [#Ding2024HYPER] Ding, X., Zhao, Y. and Akoglu, L., 2024. Fast Unsupervised Deep Outlier Model Selection with Hypernetworks. *KDD*.

.. [#Ding2026From] Ding, X., Wen, H., Klüttermann, S. and Akoglu, L., 2026. From Zero to Hero: Advancing Zero-Shot Foundation Models for Tabular Outlier Detection. *ICML*.

.. [#Djenouri2018Outlier] Djenouri, Y. and Zimek, A., 2018, June. Outlier detection in urban traffic data. In *Proceedings of the 8th International Conference on Web Intelligence, Mining and Semantics*. ACM.

.. [#Domingues2018A] Domingues, R., Filippone, M., Michiardi, P. and Zouaoui, J., 2018. A comparative evaluation of outlier detection algorithms: Experiments and analyses. *Pattern Recognition*, 74, pp.406-421.

.. [#Dong2024NNGMix] Dong, H., Frusque, G., Zhao, Y., Chatzi, E. and Fink, O., 2024. NNG-Mix: Improving Semi-supervised Anomaly Detection with Pseudo-anomaly Generation. *IEEE Transactions on Neural Networks and Learning Systems*.

.. [#Durani2025Weakly] Durani, W., Nitzl, T., Plant, C. and Böhm, C., 2025. Weakly Supervised Anomaly Detection via Dual-Tailed Kernel. *ICML*.

.. [#Emmott2015A] Emmott, A., Das, S., Dietterich, T., Fern, A. and Wong, W.K., 2015. A meta-analysis of the anomaly detection problem. arXiv preprint arXiv:1503.01158.

.. [#Ergen2019Unsupervised] Ergen, T. and Kozat, S.S., 2019. Unsupervised Anomaly Detection With LSTM Neural Networks. *IEEE transactions on neural networks and learning systems*.

.. [#Falcao2019Quantitative] Falcão, F., Zoppi, T., Silva, C.B.V., Santos, A., Fonseca, B., Ceccarelli, A. and Bondavalli, A., 2019, April. Quantitative comparison of unsupervised anomaly detection algorithms for intrusion detection. In *Proceedings of the 34th ACM/SIGAPP Symposium on Applied Computing*, (pp. 318-327). ACM.

.. [#Frotscher2026Deep] Frotscher, A., Baumgartner, C.F. and Wolfers, T., 2026. Deep unsupervised anomaly detection in structural brain MRI: large-scale benchmarking and bias analysis. *npj Digital Medicine*.

.. [#GarciaTeodoro2009Anomaly] Garcia-Teodoro, P., Diaz-Verdejo, J., Maciá-Fernández, G. and Vázquez, E., 2009. Anomaly-based network intrusion detection: Techniques, systems and challenges. *Computers & Security*\ , 28(1-2), pp.18-28.

.. [#Ghorbani2024PATE] Ghorbani, R., Reinders, M.J.T. and Tax, D.M.J., 2024. PATE: Proximity-Aware Time series anomaly Evaluation. *KDD*.

.. [#Goldstein2016A] Goldstein, M. and Uchida, S., 2016. A comparative evaluation of unsupervised anomaly detection algorithms for multivariate data. *PloS one*\ , 11(4), p.e0152173.

.. [#Gu2024AnomalyGPT] Gu, Z., Zhu, B., Zhu, G., Chen, Y., Tang, M. and Wang, J., 2024. AnomalyGPT: Detecting Industrial Anomalies Using Large Vision-Language Models. *AAAI*.

.. [#Guan2026LogLLM] Guan, W., Cao, J., Qian, S., Gao, J. and Ouyang, C., 2026. LogLLM: Log-based Anomaly Detection Using Large Language Models. *IEEE Transactions on Software Engineering*.

.. [#Guo2025Dinomaly] Guo, J., Lu, S., Zhang, W., Chen, F., Li, H. and Liao, H., 2025. Dinomaly: The Less Is More Philosophy in Multi-Class Unsupervised Anomaly Detection. *CVPR*.

.. [#Gupta2014Outlier] Gupta, M., Gao, J., Aggarwal, C.C. and Han, J., 2014. Outlier detection for temporal data: A survey. *IEEE Transactions on Knowledge and Data Engineering*\ , 26(9), pp.2250-2267.

.. [#Hariri2019Extended] Hariri, S., Kind, M.C. and Brunner, R.J., 2019. Extended Isolation Forest. *IEEE Transactions on Knowledge and Data Engineering*.

.. [#HecklerKram2026MVTec] Heckler-Kram, L., Neudeck, J.H., Scheler, U., König, R. and Steger, C., 2026. The MVTec AD 2 Dataset: Advanced Scenarios for Unsupervised Anomaly Detection. *International Journal of Computer Vision*.

.. [#Hendrycks2019Deep] Hendrycks, D., Mazeika, M. and Dietterich, T.G., 2019. Deep Anomaly Detection with Outlier Exposure. International Conference on Learning Representations (ICLR).

.. [#Hirth2026Denoising] Hirth, M., Koberg, L., Jazdi, N. and Kasneci, E., 2026. Denoising without Diffusion: Fixed-Noise Denoiser Anomaly Detection in Tabular Data. *ICML*.

.. [#Ho2025Graph] Ho, T.K.K., Karami, A. and Armanfard, N., 2025. Graph Anomaly Detection in Time Series: A Survey. *IEEE Transactions on Pattern Analysis and Machine Intelligence*.

.. [#Hodge2004A] Hodge, V. and Austin, J., 2004. A survey of outlier detection methodologies. *Artificial intelligence review*\ , 22(2), pp.85-126.

.. [#Hojjati2022Self] Hojjati, H., Ho, T.K.K. and Armanfard, N., 2024. Self-Supervised Anomaly Detection in Computer Vision and Beyond: A Survey and Outlook. *Neural Networks*, 172, 106106.

.. [#Huang2025Deep] Huang, H., Wang, P., Pei, J., Wang, J., Alexanian, S. and Niyato, D., 2025. Deep Learning Advancements in Anomaly Detection: A Comprehensive Survey. *IEEE Internet of Things Journal*.

.. [#Hundman2018Detecting] Hundman, K., Constantinou, V., Laporte, C., Colwell, I. and Soderstrom, T., 2018, July. Detecting spacecraft anomalies using lstms and nonparametric dynamic thresholding. In *Proceedings of the 24th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining*, (pp. 387-395). ACM.

.. [#Kannan2017Outlier] Kannan, R., Woo, H., Aggarwal, C.C. and Park, H., 2017, June. Outlier detection for text data. In *Proceedings of the 2017 SIAM International Conference on Data Mining*, pp. 489-497. Society for Industrial and Applied Mathematics.

.. [#Khan2024Impact] Khan, Z.A., Shin, D., Bianculli, D. and Briand, L., 2024. Impact of Log Parsing on Deep Learning-Based Anomaly Detection. *Empirical Software Engineering*.

.. [#Kim2026Complexity] Kim, J., Yoon, S., Ko, Y.M., Kim, Y., Kim, S.I. and Tae, J., 2026. Complexity- and Statistics-Guided Anomaly Detection in Time Series Foundation Models. *ICLR*.

.. [#Kotowski2026European] Kotowski, K., Haskamp, C., Andrzejewski, J., Ruszczak, B., Nalepa, J., Lakey, D., Collins, P., Martinez-Heras, J. and De Canio, G., 2026. European Space Agency Dataset and Benchmark for Real-World Anomaly Detection in Spacecraft Time Series. *Journal of Data-centric Machine Learning Research*.

.. [#Kriegel2010Outlier] Kriegel, H.P., Kröger, P. and Zimek, A., 2010. Outlier detection techniques. *Tutorial at ACM SIGKDD 2010*.

.. [#Jiang2023adgym] Jiang, M., Hou, C., Zheng, A., Han, S., Huang, H., Wen, Q., Hu, X. and Zhao, Y., 2023. ADGym: Design Choices for Deep Anomaly Detection. *NeurIPS*, Datasets and Benchmarks Track.

.. [#Jiang2023weakly] Jiang, M., Hou, C., Zheng, A., Hu, X., Han, S., Huang, H., He, X., Yu, P.S. and Zhao, Y., 2023. Weakly supervised anomaly detection: A survey. arXiv preprint arXiv:2302.04549.

.. [#Jiang2025MMAD] Jiang, X., Li, J., Deng, H., Liu, Y., Gao, B., Zhou, Y., Li, J., Wang, C. and Zheng, F., 2025. MMAD: A Comprehensive Benchmark for Multimodal Large Language Models in Industrial Anomaly Detection. In *ICLR 2025*.

.. [#Lai2021Revisiting] Lai, K.H., Zha, D., Xu, J., Zhao, Y., Wang, G. and Hu, X., 2021. Revisiting Time Series Outlier Detection: Definitions and Benchmarks. *NeurIPS*, Datasets and Benchmarks Track.

.. [#Lai2021TODS] Lai, K.H., Zha, D., Wang, G., Xu, J., Zhao, Y., Kumar, D., Chen, Y., Zumkhawaka, P., Wan, M., Martinez, D., et al., 2021. TODS: An Automated Time Series Outlier Detection System. *AAAI Demo*.

.. [#Lamba2019Learning] Lamba, H. and Akoglu, L., 2019, May. Learning On-the-Job to Re-rank Anomalies from Top-1 Feedback. In *Proceedings of the 2019 SIAM International Conference on Data Mining (SDM)*, pp. 612-620. Society for Industrial and Applied Mathematics.

.. [#Landauer2023Deep] Landauer, M., Onder, S., Skopik, F. and Wurzenberger, M., 2023. Deep Learning for Anomaly Detection in Log Data: A Survey. *Machine Learning with Applications*.

.. [#Landauer2024Critical] Landauer, M., Skopik, F. and Wurzenberger, M., 2024. A Critical Review of Common Log Data Sets Used for Evaluation of Sequence-based Anomaly Detection Techniques. *FSE*.

.. [#Lavin2015Evaluating] Lavin, A. and Ahmad, S., 2015, December. Evaluating Real-Time Anomaly Detection Algorithms--The Numenta Anomaly Benchmark. In *2015 IEEE 14th International Conference on Machine Learning and Applications (ICMLA)* (pp. 38-44). IEEE.

.. [#Lazarevic2008Data] Lazarevic, A., Banerjee, A., Chandola, V., Kumar, V. and Srivastava, J., 2008, September. Data mining for anomaly detection. *Tutorial at ECML PKDD 2008*.

.. [#Leveni2024Online] Leveni, F., Weigert Cassales, G., Pfahringer, B., Bifet, A. and Boracchi, G., 2024. Online Isolation Forest. *ICML*.

.. [#Li2019MAD] Li, D., Chen, D., Jin, B., Shi, L., Goh, J. and Ng, S.K., 2019, September. MAD-GAN: Multivariate anomaly detection for time series data with generative adversarial networks. In *International Conference on Artificial Neural Networks* (pp. 703-716). Springer, Cham.

.. [#Li2020COPOD] Li, Z., Zhao, Y., Botta, N., Ionescu, C. and Hu, X. COPOD: Copula-Based Outlier Detection. *IEEE International Conference on Data Mining (ICDM)*, 2020.

.. [#Li2021ECOD] Li, Z., Zhao, Y., Hu, X., Botta, N., Ionescu, C. and Chen, H. G. ECOD: Unsupervised Outlier Detection Using Empirical Cumulative Distribution Functions. *IEEE Transactions on Knowledge and Data Engineering (TKDE)*, 2022.

.. [#Li2023Deep] Li, A., Qiu, C., Kloft, M., Smyth, P., Mandt, S. and Rudolph, M., 2023. Deep Anomaly Detection under Labeling Budget Constraints. *ICML*.

.. [#Li2023XAD] Li, Z., Zhu, Y. and Van Leeuwen, M., 2023. A survey on explainable anomaly detection. *ACM Transactions on Knowledge Discovery from Data*, 18(1), pp.1-54.

.. [#Li2023QCAD] Li, Z. and Van Leeuwen, M., 2023. Explainable contextual anomaly detection using quantile regression forests. *Data Mining and Knowledge Discovery*, 37(6), pp.2517-2563.

.. [#Li2024MuSc] Li, X., Huang, Z., Xue, F. and Zhou, Y., 2024. MuSc: Zero-Shot Industrial Anomaly Classification and Segmentation with Mutual Scoring of the Unlabeled Images. *ICLR*.

.. [#Li2024NLPADBench] Li, Y., Li, J., Xiao, Z., Yang, T., Nian, Y., Hu, X. and Zhao, Y., 2025. NLP-ADBench: NLP Anomaly Detection Benchmark. *Findings of the Association for Computational Linguistics: EMNLP 2025*.

.. [#Li2025Scalable] Li, Z., Huang, Q., Zhu, Y., Yang, L., Amiri, M.M., van Stein, N. and van Leeuwen, M., 2025. Scalable, Explainable and Provably Robust Anomaly Detection with One-Step Flow Matching. *NeurIPS*.

.. [#Li2026OneforAll] Li, S., Liu, Y., Zheng, Y., Cao, X., Pan, S. and Shen, H.T., 2026. Towards One-for-All Anomaly Detection for Tabular Data. *ICML*.

.. [#Lin2024UniGAD] Lin, Y., Tang, J., Zi, C., Zhao, H.V., Yao, Y. and Li, J., 2024. UniGAD: Unifying Multi-level Graph Anomaly Detection. *NeurIPS*.

.. [#Lin2025Survey] Lin, Y., Chang, Y., Tong, X., Yu, J., Liotta, A., Huang, G., Song, W., Zeng, D., Wu, Z., Wang, Y., et al., 2025. A Survey on RGB, 3D, and Multimodal Approaches for Unsupervised Industrial Image Anomaly Detection. *Information Fusion*.

.. [#Liu2008Isolation] Liu, F.T., Ting, K.M. and Zhou, Z.H., 2008, December. Isolation forest. In *International Conference on Data Mining*\ , pp. 413-422. IEEE.

.. [#Liu2018Clustering] Liu, H., Li, J., Wu, Y. and Fu, Y., 2019. Clustering with outlier removal. *IEEE transactions on knowledge and data engineering*.

.. [#Liu2018Contextual] Liu, N., Shin, D. and Hu, X., 2017. Contextual outlier interpretation. In *International Joint Conference on Artificial Intelligence (IJCAI-18)*, pp.2461-2467.

.. [#Liu2019Generative] Liu, Y., Li, Z., Zhou, C., Jiang, Y., Sun, J., Wang, M. and He, X., 2019. Generative Adversarial Active Learning for Unsupervised Outlier Detection. *IEEE transactions on knowledge and data engineering*.

.. [#Li2020AutoOD] Li, Y., Chen, Z., Zha, D., Zhou, K., Jin, H., Chen, H. and Hu, X., 2022. Automated Anomaly Detection via Curiosity-Guided Search and Self-Imitation Learning. *IEEE Transactions on Neural Networks and Learning Systems*, 33(6), pp.2365-2377.

.. [#Liu2022Benchmarking] Liu, K., Dou, Y., Zhao, Y., Ding, X., Hu, X., Zhang, R., Ding, K., Chen, C., Peng, H., Shu, K., Sun, L., Li, J., Chen, G.H., Jia, Z. and Yu, P.S., 2022. BOND: Benchmarking Unsupervised Outlier Node Detection on Static Attributed Graphs. *NeurIPS Datasets and Benchmarks Track*.

.. [#Liu2023Real3DAD] Liu, J., Xie, G., Chen, R., Li, X., Wang, J., Liu, Y., Wang, C. and Zheng, F., 2023. Real3D-AD: A Dataset of Point Cloud Anomaly Detection. *NeurIPS*.

.. [#Liu2024ARC] Liu, Y., Li, S., Zheng, Y., Chen, Q., Zhang, C. and Pan, S., 2024. ARC: A Generalist Graph Anomaly Detector with In-Context Learning. *NeurIPS*.

.. [#Liu2024Deep] Liu, J., Xie, G., Wang, J., Li, S., Wang, C., Zheng, F. and Jin, Y., 2024. Deep Industrial Image Anomaly Detection: A Survey. *Machine Intelligence Research*.

.. [#Liu2024Elephant] Liu, Q. and Paparrizos, J., 2024. The Elephant in the Room: Towards A Reliable Time-Series Anomaly Detection Benchmark. *NeurIPS 2024 Datasets and Benchmarks Track*.

.. [#Liu2026Anomaly] Liu, Y., Liu, J., Li, C., Xi, R., Li, W., Cao, L., Wang, J., Yang, L.T., Yuan, J. and Zhou, W., 2026. Anomaly Detection and Generation with Diffusion Models: A Survey. *IEEE Transactions on Pattern Analysis and Machine Intelligence*.

.. [#Livernoche2024Diffusion] Livernoche, V., Jain, V., Hezaveh, Y. and Ravanbakhsh, S., 2024. On Diffusion Modeling for Anomaly Detection. *ICLR*.

.. [#Liznerski2021Explainable] Liznerski, P., Ruff, L., Vandermeulen, R.A., Franks, B.J., Kloft, M. and Müller, K.R., 2021. Explainable Deep One-Class Classification. *ICLR*.

.. [#Ma2021A] Ma, X., Wu, J., Xue, S., Yang, J., Zhou, C., Sheng, Q.Z., Xiong, H. and Akoglu, L., 2021. A comprehensive survey on graph anomaly detection with deep learning. *IEEE Transactions on Knowledge and Data Engineering*.

.. [#Ma2023UOMS] Ma, M.Q., Zhao, Y., Zhang, X. and Akoglu, L., 2023. The Need for Unsupervised Outlier Model Selection: A Review and Evaluation of Internal Evaluation Strategies. *ACM SIGKDD Explorations Newsletter*.

.. [#Macha2018Explaining] Macha, M. and Akoglu, L., 2018. Explaining anomalies in groups with characterizing subspace rules. Data Mining and Knowledge Discovery, 32(5), pp.1444-1480.

.. [#Manzoor2018Outlier] Manzoor, E., Lamba, H. and Akoglu, L. Outlier Detection in Feature-Evolving Data Streams. In *24th ACM SIGKDD International Conference on Knowledge Discovery and Data mining (KDD)*. 2018.

.. [#Mezhoudi2026DyGADBench] Mezhoudi, M.N., Lachaud, G., Diao, Y., Möller, T., Barry, M. and Bifet, A., 2026. DyGADBench: A Comprehensive Benchmark for Anomaly Detection in Dynamic Graphs. *KDD*.

.. [#Micenkova2015Learning] Micenková, B., McWilliams, B. and Assent, I., 2015. Learning representations for outlier detection on a budget. arXiv preprint arXiv:1507.08104.

.. [#Gupta2018Beyond] Gupta, N., Eswaran, D., Shah, N., Akoglu, L. and Faloutsos, C., Beyond Outlier Detection: LookOut for Pictorial Explanation. *ECML PKDD 2018*.

.. [#Han2022Adbench] Han, S., Hu, X., Huang, H., Jiang, M. and Zhao, Y., 2022. ADBench: Anomaly Detection Benchmark. *NeurIPS Datasets and Benchmarks Track*.

.. [#Miyai2025Generalized] Miyai, A., Yang, J., Zhang, J., Ming, Y., Lin, Y., Yu, Q., Irie, G., Joty, S., Li, Y., Li, H., et al., 2025. Generalized Out-of-Distribution Detection and Beyond in Vision Language Model Era: A Survey. *Transactions on Machine Learning Research*.

.. [#Mou2026MultiModal] Mou, X., Wu, Z., Luo, C., Chen, S., Liu, X., Hu, C. and Yang, R., 2026. Multi-Modal Anomaly Detection: A Survey. *IEEE Transactions on Big Data*.

.. [#Pan2026Explainable] Pan, J., Liu, Y., Miao, R., Ding, K., Zheng, Y., Nguyen, Q.V.H., Liew, A.W.C. and Pan, S., 2026. Explainable and Fine-Grained Safeguarding of LLM Multi-Agent Systems via Bi-Level Graph Anomaly Detection. *ACL*.

.. [#Pang2016Unsupervised] Pang, G., Cao, L., Chen, L. and Liu, H., 2016, December. Unsupervised feature selection for outlier detection by modelling hierarchical value-feature couplings. In Data Mining (ICDM), 2016 IEEE 16th International Conference on (pp. 410-419). IEEE.

.. [#Pang2017Learning] Pang, G., Cao, L., Chen, L. and Liu, H., 2017, August. Learning homophily couplings from non-iid data for joint feature selection and noise-resilient outlier detection. In Proceedings of the 26th International Joint Conference on Artificial Intelligence (pp. 2585-2591). AAAI Press.

.. [#Pang2018Learning] Pang, G., Cao, L., Chen, L. and Liu, H., 2018. Learning Representations of Ultrahigh-dimensional Data for Random Distance-based Outlier Detection. In *24th ACM SIGKDD International Conference on Knowledge Discovery and Data mining (KDD)*. 2018.

.. [#Pang2020Deep] Pang, G., Shen, C., Cao, L. and Hengel, A.V.D., 2021. Deep Learning for Anomaly Detection: A Review. ACM Computing Surveys (CSUR), 54(2), pp.1-38.

.. [#Pang2021Deep] Pang, G., Cao, L. and Aggarwal, C., 2021. Deep Learning for Anomaly Detection. *Tutorial at WSDM 2021*.

.. [#Pang2021Toward] Pang, G. and Aggarwal, C., 2021, August. Toward explainable deep anomaly detection. In *KDD* (pp. 4056-4057).

.. [#Pang2023recent] Guansong Pang, Joey Tianyi Zhou, Radu Tudor Ionescu, Yu Tian, and Kihyuk Sohn. "Recent Advances in Anomaly Detection". In: *CVPR'23*. Vancouver, Canada.

.. [#Panjei2022survey] Panjei, E., Gruenwald, L., Leal, E., Nguyen, C. and Silvia, S., 2022. A survey on outlier explanations. *VLDB Journal*.

.. [#Paparrizos2025Advances] Paparrizos, J., Boniol, P., Liu, Q. and Palpanas, T., 2025. Advances in Time-Series Anomaly Detection: Algorithms, Benchmarks, and Evaluation Measures. *KDD*.

.. [#Park2025LLMTSAD] Park, J., Jung, K., Lee, D., Lee, H., Gwak, D., Park, C., Choo, J. and Cho, J., 2025. Delving into Large Language Models for Effective Time-Series Anomaly Detection. In *NeurIPS 2025*.

.. [#Pelleg2005Active] Pelleg, D. and Moore, A.W., 2005. Active learning for anomaly and rare-category detection. In *Advances in neural information processing systems*\, pp. 1073-1080.

.. [#Phan2026Automatic] Phan, H.P., Vu, T.A., Kieu, T., Xuan, S.H., Yang, B. and Jensen, C.S., 2026. Automatic Unsupervised Ensemble Outlier Model Selection. *ICML*.

.. [#Qiao2025AnomalyGFM] Qiao, H., Niu, C., Chen, L. and Pang, G., 2025. AnomalyGFM: Graph Foundation Model for Zero/Few-shot Anomaly Detection. *KDD*.

.. [#Qiao2025Deep] Qiao, H., Tong, H., An, B., King, I., Aggarwal, C. and Pang, G., 2025. Deep Learning for Graph Anomaly Detection. *IJCAI*.

.. [#Qiao2025DeepGraph] Qiao, H., Tong, H., An, B., King, I., Aggarwal, C. and Pang, G., 2025. Deep Graph Anomaly Detection: A Survey and New Perspectives. *IEEE Transactions on Knowledge and Data Engineering*.

.. [#Qiu2022Latent] Qiu, C., Li, A., Kloft, M., Rudolph, M. and Mandt, S., 2022. Latent Outlier Exposure for Anomaly Detection with Contaminated Data. *ICML*.

.. [#Qiu2025AssociationFocused] Qiu, T., Li, W., Feng, Z., Lei, J., Wang, T., Gao, Y., Song, M. and Gao, Y., 2025. Association-Focused Path Aggregation for Graph Fraud Detection. *NeurIPS*.

.. [#Qiu2025TAB] Qiu, X., Li, Z., Qiu, W., Hu, S., Zhou, L., Wu, X., Li, Z., Guo, C., Zhou, A., Sheng, Z., et al., 2025. TAB: Unified Benchmarking of Time Series Anomaly Detection Methods. *Proceedings of the VLDB Endowment*.

.. [#Radovanovic2015Reverse] Radovanović, M., Nanopoulos, A. and Ivanović, M., 2015. Reverse nearest neighbors in unsupervised distance-based outlier detection. *IEEE transactions on knowledge and data engineering*, 27(5), pp.1369-1382.

.. [#Ramaswamy2000Efficient] Ramaswamy, S., Rastogi, R. and Shim, K., 2000, May. Efficient algorithms for mining outliers from large data sets. *ACM SIGMOD Record*\ , 29(2), pp. 427-438.

.. [#Ranshous2015Anomaly] Ranshous, S., Shen, S., Koutra, D., Harenberg, S., Faloutsos, C. and Samatova, N.F., 2015. Anomaly detection in dynamic networks: a survey. Wiley Interdisciplinary Reviews: Computational Statistics, 7(3), pp.223-247.

.. [#Reiss2024From] Reiss, T., Kour, G., Zwerdling, N., Anaby-Tavor, A. and Hoshen, Y., 2024. From Zero to Hero: Cold-Start Anomaly Detection. *ACL Findings*.

.. [#Ren2019Time] Ren, H., Xu, B., Wang, Y., Yi, C., Huang, C., Kou, X., Xing, T., Yang, M., Tong, J. and Zhang, Q., 2019. Time-Series Anomaly Detection Service at Microsoft. In *Proceedings of the 25th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining*. ACM.

.. [#Riazi2019Detecting] Riazi, M., Zaiane, O., Takeuchi, T., Maltais, A., Günther, J. and Lipsett, M., Detecting the Onset of Machine Failure Using Anomaly Detection Methods.

.. [#Ro2015Outlier] Ro, K., Zou, C., Wang, Z. and Yin, G., 2015. Outlier detection for high-dimensional data. *Biometrika*, 102(3), pp.589-599.

.. [#Roth2022Total] Roth, K., Pemula, L., Zepeda, J., Schölkopf, B., Brox, T. and Gehler, P., 2022. Towards Total Recall in Industrial Anomaly Detection. *CVPR*.

.. [#Salehi2018A] Salehi, Mahsa & Rashidi, Lida. (2018). A Survey on Anomaly detection in Evolving Data: [with Application to Forest Fire Risk Prediction]. *ACM SIGKDD Explorations Newsletter*. 20. 13-23.

.. [#Salehi2021A] Salehi, M., Mirzaei, H., Hendrycks, D., Li, Y., Rohban, M.H. and Sabokrou, M., 2022. A Unified Survey on Anomaly, Novelty, Open-Set, and Out-of-Distribution Detection: Solutions and Future Challenges. *Transactions on Machine Learning Research*.

.. [#Scholkopf2001Estimating] Schölkopf, B., Platt, J.C., Shawe-Taylor, J., Smola, A.J. and Williamson, R.C., 2001. Estimating the support of a high-dimensional distribution. *Neural Computation*, 13(7), pp.1443-1471.

.. [#Sehwag2021SSD] Sehwag, V., Chiang, M., Mittal, P., 2021. SSD: A Unified Framework for Self-Supervised Outlier Detection. *International Conference on Learning Representations (ICLR)*.

.. [#Shah2025SEAD] Shah, S.G., Sankararaman, A., Narayanaswamy, B.M. and Singh, V., 2025. SEAD: Unsupervised Ensemble of Streaming Anomaly Detectors. *ICML*.

.. [#Shekhar2021FAIROD] Shekhar, S., Shah, N. and Akoglu, L., 2021. FAIROD: Fairness-aware Outlier Detection. AAAI/ACM Conference on AI, Ethics, and Society (AIES).

.. [#Siddiqui2019Sequential] Siddiqui, M.A., Fern, A., Dietterich, T.G. and Wong, W.K., 2019. Sequential Feature Explanations for Anomaly Detection. *ACM Transactions on Knowledge Discovery from Data (TKDD)*, 13(1), p.1.

.. [#Sperl2021A3] Sperl, P., Schulze, J.-P., and Böttinger, K., 2021. Activation Anomaly Analysis. *European Conference on Machine Learning and Data Mining (ECML-PKDD) 2020*.

.. [#Suri2019Research] Suri, N.R. and Athithan, G., 2019. Research Issues in Outlier Detection. In *Outlier Detection: Techniques and Applications*, pp. 29-51. Springer, Cham.

.. [#Sylligardos2025MSAD] Sylligardos, E., Paparrizos, J., Palpanas, T., Senellart, P. and Boniol, P., 2025. MSAD: A Deep Dive into Model Selection for Time series Anomaly Detection. *VLDB Journal*.

.. [#Tang2015Mining] Tang, G., Pei, J., Bailey, J. and Dong, G., 2015. Mining multidimensional contextual outliers from categorical relational data. *Intelligent Data Analysis*, 19(5), pp.1171-1192.

.. [#Tang2023GADBench] Tang, J., Hua, F., Gao, Z., Zhao, P. and Li, J., 2023. GADBench: Revisiting and Benchmarking Supervised Graph Anomaly Detection. *NeurIPS*, Datasets and Benchmarks Track.

.. [#Thimonier2024Beyond] Thimonier, H., Popineau, F., Rimmel, A. and Doan, B.L., 2024. Beyond Individual Input for Deep Anomaly Detection on Tabular Data. *ICML*.

.. [#Tian2021Weaklysupervised] Tian, Y., Pang, G., Chen, Y., Singh, R., Verjans, J.W. and Carneiro, G., 2021. Weakly-supervised Video Anomaly Detection with Robust Temporal Feature Magnitude Learning. *ICCV*.

.. [#Ting2018Which] Ting, KM., Aryal, S. and Washio, T., 2018, Which Anomaly Detector should I use? *Tutorial at ICDM 2018*.

.. [#Ting2020Isolation] Ting, Kai Ming, Bi-Cun Xu, Takashi Washio, and Zhi-Hua Zhou. "Isolation Distributional Kernel: A New Tool for Kernel based Anomaly Detection." In *Proceedings of the 26th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining*, pp. 198-206. 2020.

.. [#Tsai2025AnoLLM] Tsai, C.P., Teng, G., Wallis, P. and Ding, W., 2025. AnoLLM: Large Language Models for Tabular Anomaly Detection. *ICLR*.

.. [#Wagner2026Formally] Wagner, D., Nair, A., Franks, B.J., Arweiler, J., Muraleedharan, A., Jungjohann, I., Hartung, F., Balinskyy, A., Varshneya, S., Ahuja, M.C., et al., 2026. Formally Exploring Time-Series Anomaly Detection Evaluation Metrics. *AISTATS*.

.. [#Wang2019Effective] Wang, S., Zeng, Y., Liu, X., Zhu, E., Yin, J., Xu, C. and Kloft, M., 2019. Effective End-to-end Unsupervised Outlier Detection via Inlier Priority of Discriminative Network. In *33rd Conference on Neural Information Processing Systems*.

.. [#Wang2019Progress] Wang, H., Bah, M.J. and Hammad, M., 2019. Progress in Outlier Detection Techniques: A Survey. *IEEE Access*, 7, pp.107964-108000.

.. [#Wang2020Deep] Wang, R., Nie, K., Chang, Y. J., Gong, X., Wang, T., Yang, Y., Long, B.,  2020. Deep Learning for Anomaly Detection. *Tutorial at KDD 2020*.

.. [#Wang2024RealIAD] Wang, C., Zhu, W., Gao, B.B., Gan, Z., Zhang, J., Gu, Z., Qian, S., Chen, M. and Ma, L., 2024. Real-IAD: A Real-World Multi-View Dataset for Benchmarking Versatile Industrial Anomaly Detection. *CVPR*.

.. [#Wang2025Unifying] Wang, Y., Liu, Y., Shen, X., Li, C., Miao, R., Ding, K., Wang, Y., Pan, S. and Wang, X., 2025. Unifying Unsupervised Graph-Level Anomaly Detection and Out-of-Distribution Detection: A Benchmark. *ICLR*.

.. [#WellerFahy2015A] Weller-Fahy, D.J., Borghetti, B.J. and Sodemann, A.A., 2015. A survey of distance and similarity measures used within network intrusion anomaly detection. *IEEE Communications Surveys & Tutorials*\ , 17(1), pp.70-91.

.. [#Wu2020Not] Wu, P., Liu, J., Shi, Y., Sun, Y., Shao, F., Wu, Z. and Yang, Z., 2020. Not only Look, but also Listen: Learning Multimodal Violence Detection under Weak Supervision. *ECCV*.

.. [#Wu2026Deep] Wu, P., Pan, C., Yan, Y., Pang, G., Yan, Q., Wang, P. and Zhang, Y., 2026. Deep Learning for Video Anomaly Detection: A Review. *IEEE Transactions on Neural Networks and Learning Systems*.

.. [#Xiang2023OptIForest] Xiang, H., Zhang, X., Hu, H., Qi, L., Dou, W., Dras, M., Beheshti, A. and Xu, X., 2023. OptIForest: Optimal Isolation Forest for Anomaly Detection. *IJCAI*.

.. [#Xiao2025Fairnessaware] Xiao, F., Tang, X. and Fan, J., 2025. Fairness-aware Anomaly Detection via Fair Projection. *NeurIPS*.

.. [#Xiao2026TextADBench] Xiao, F. and Fan, J., 2026. Text-ADBench: Text Anomaly Detection Benchmark Based on LLM Embeddings. *IEEE Transactions on Neural Networks and Learning Systems*.

.. [#Xu2021Beyond] Xu, H., Wang, Y., Jian, S., Huang, Z., Wang, Y., Liu, N. and Li, F., 2021, April. Beyond Outlier Detection: Outlier Interpretation by Attention-Guided Triplet Deviation Network. In *Proceedings of the Web Conference* 2021 (pp. 1328-1339).

.. [#Xu2023Deep] Xu, H., Pang, G., Wang, Y., Wang, Y., 2023. Deep Isolation Forest for Anomaly Detection. *IEEE Transactions on Knowledge and Data Engineering*.

.. [#Xu2023Fascinating] Xu, H., Wang, Y., Wei, J., Jian, S., Li, Y., Liu, N., 2023. Fascinating Supervisory Signals and Where to Find Them: Deep Anomaly Detection with Scale Learning. *International Conference on Machine Learning (ICML)*.

.. [#Xu2024LLMsurvey] Xu, R. and Ding, K., 2025. Large Language Models for Anomaly and Out-of-Distribution Detection: A Survey. *Findings of the Association for Computational Linguistics: NAACL 2025*.

.. [#Xu2025TAGAD] Xu, H., Qian, R., Yao, Z., Liu, Z., Li, L., Li, Y., Li, Y., Zheng, W., Rosa, D., Barcklow, D., et al., 2025. LLM-Powered Text-Attributed Graph Anomaly Detection via Retrieval-Augmented Reasoning. *arXiv preprint*.

.. [#Xu2025ZeroShot] Xu, J., Lo, S.Y., Safaei, B., Patel, V.M. and Dwivedi, I., 2025. Towards Zero-Shot Anomaly Detection and Reasoning with Multimodal Large Language Models. *CVPR*.

.. [#Xu2026Generalist] Xu, Y., Chen, Z., Peng, Z., Wang, S., Shi, B., Dong, B. and Shen, C., 2026. Generalist Graph Anomaly Detection via Prototype-Based Distillation. *ICML*.

.. [#Xu2026VisualTimeAnomaly] Xu, X., Wang, H., Liang, Y., Yu, P.S., Zhao, Y. and Shu, K., 2026. Can Multimodal LLMs Perform Time Series Anomaly Detection? *WWW*.

.. [#Yang2024ADLLM] Yang, T., Nian, Y., Li, S., Xu, R., Li, Y., Li, J., Xiao, Z., Hu, X., Rossi, R., Ding, K., Hu, X. and Zhao, Y., 2025. AD-LLM: Benchmarking Large Language Models for Anomaly Detection. *Findings of the Association for Computational Linguistics: ACL 2025*.

.. [#Yang2024Generalized] Yang, J., Zhou, K., Li, Y. and Liu, Z., 2024. Generalized Out-of-Distribution Detection: A Survey. *International Journal of Computer Vision*.

.. [#Yang2024Try] Yang, L., Chen, J., Gao, S., Gong, Z., Zhang, H., Kang, Y. and Li, H., 2024. Try with Simpler -- An Evaluation of Improved Principal Component Analysis in Log-based Anomaly Detection. *ACM Transactions on Software Engineering and Methodology*.

.. [#Yang2025ADAGENT] Yang, T., Liu, J., Siu, W., Wang, J., Qian, Z., Song, C., Cheng, C., Hu, X., and Zhao, Y. "AD-AGENT: A Multi-agent Framework for End-to-end Anomaly Detection." Findings of IJCNLP-AACL, 2025.

.. [#Yang2025MoniTor] Yang, S., Feng, Y., Liu, Y., Zhang, J. and Qin, J., 2025. MoniTor: Exploiting Large Language Models with Instruction for Online Video Anomaly Detection. *NeurIPS*.

.. [#Yang2026TimeRA] Yang, Y., Liu, Z., Song, L., Ying, K., Wang, S., Bamford, J.T., Vyetrenko, S., Bian, J. and Wen, Q., 2026. Time-RA: Towards Time Series Reasoning for Anomaly Diagnosis with LLM Feedback. *ACL Findings*.

.. [#Yao2026Rethinking] Yao, X., Zhou, S., Wu, Z., Hou, C., Liang, S., Wang, S., Huang, H., Han, S. and Jiang, M., 2026. Rethinking Weak Supervision in Anomaly Detection: A Comprehensive Benchmark. *KDD*.

.. [#Yin2024MCM] Yin, J., Qiao, Y., Zhou, Z., Wang, X. and Yang, J., 2024. MCM: Masked Cell Modeling for Anomaly Detection in Tabular Data. *ICLR*.

.. [#Yoo2023DSV] Yoo, J., Zhao, Y., Zhao, L. and Akoglu, L., 2023. DSV: An Alignment Validation Loss for Self-supervised Outlier Model Selection. *ECML-PKDD*.

.. [#Yoon2019NETS] Yoon, S., Lee, J. G., & Lee, B. S., 2019. NETS: extremely fast outlier detection from a data stream via set-based processing. Proceedings of the VLDB Endowment, 12(11), 1303-1315.

.. [#Yoon2020STARE] Yoon, S., Lee, J. G., & Lee, B. S., 2020. Ultrafast local outlier detection from a data stream with stationary region skipping. In Proceedings of the 26th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining (pp. 1181-1191)

.. [#Yoon2021MDUAL] Yoon, S., Shin, Y., Lee, J. G., & Lee, B. S. (2021, June). Multiple dynamic outlier-detection from a data stream by exploiting duality of data and queries. In Proceedings of the 2021 International Conference on Management of Data (SIGMOD).

.. [#Yoon2022ARCUS] Yoon, S., Lee, Y., Lee, J.G. and Lee, B.S., 2022, August. Adaptive Model Pooling for Online Deep Anomaly Detection from a Complex Evolving Data Stream. In Proceedings of the 28th ACM SIGKDD Conference on Knowledge Discovery and Data Mining (pp. 2347-2357).

.. [#Yoon2026ReTabAD] Yoon, S., Kim, D., Yoon, S., Sim, Y.S., Yoa, S., Cho, H.S., Lee, S., Lee, H. and Lim, W., 2026. ReTabAD: A Benchmark for Restoring Semantic Context in Tabular Anomaly Detection. *ICLR*.

.. [#You2022Unified] You, Z., Cui, L., Shen, Y., Yang, K., Lu, X., Zheng, Y. and Le, X., 2022. A Unified Model for Multi-class Anomaly Detection. *NeurIPS*.

.. [#Yu2015Glad] Yu, R., He, X. and Liu, Y., 2015. GLAD: group anomaly detection in social media analysis. *ACM Transactions on Knowledge Discovery from Data (TKDD)*\ , 10(2), p.18.

.. [#Yu2016A] Yu, R., Qiu, H., Wen, Z., Lin, C. and Liu, Y., 2016. A survey on social media anomaly detection. *ACM SIGKDD Explorations Newsletter*\ , 18(1), pp.1-14.

.. [#Yu2025CAShift] Yu, J., Xie, X., Hu, Q., Zhang, B., Zhao, Z., Lin, Y., Ma, L., Feng, R. and Liauw, F., 2025. CAShift: Benchmarking Log-Based Cloud Attack Detection under Normality Shift. *FSE*.

.. [#Yuan2024Trustworthy] Yuan, S., Xu, D. and Wu, X., 2024  Trustworthy Anomaly Detection. *Tutorial at SDM 2024*.

.. [#Zanella2024Harnessing] Zanella, L., Menapace, W., Mancini, M., Wang, Y. and Ricci, E., 2024. Harnessing Large Language Models for Training-free Video Anomaly Detection. *CVPR*.

.. [#Zha2020Meta] Zha, D., Lai, K.H., Wan, M. and Hu, X., 2020. Meta-AAD: Active Anomaly Detection with Deep Reinforcement Learning. *ICDM*.

.. [#Zhang2025Do] Zhang, M., Wang, H., Ren, P., Lin, K., Qi, Q., Sun, H., Zhuang, Z., Zhang, L., Liao, J. and Wang, J., 2025. Do LVLMs Truly Understand Video Anomalies? Revealing Hallucination via Co-Occurrence Patterns. *NeurIPS*.

.. [#Zhang2026AgentForesight] Zhang, B., Zhu, J., Shi, Z., Liu, D. and Tang, R., 2026. AgentForesight: Online Auditing for Early Failure Prediction in Multi-Agent Systems. *NeurIPS*.

.. [#Zhang2026AnomSeer] Zhang, J., Feng, L., Shi, H., Guo, X., Yu, H., Dong, Y. and Xu, D., 2026. AnomSeer: Reinforcing Multimodal LLMs to Reason for Time-Series Anomaly Detection. *ICML*.

.. [#Zhao2018Xgbod] Zhao, Y. and Hryniewicki, M.K., 2018, July. XGBOD: improving supervised outlier detection with unsupervised representation learning. In *2018 International Joint Conference on Neural Networks (IJCNN)*. IEEE.

.. [#Zhao2019LSCP] Zhao, Y., Nasrullah, Z., Hryniewicki, M.K. and Li, Z., 2019, May. LSCP: Locally selective combination in parallel outlier ensembles. In *Proceedings of the 2019 SIAM International Conference on Data Mining (SDM)*, pp. 585-593. Society for Industrial and Applied Mathematics.

.. [#Zhao2019PYOD] Zhao, Y., Nasrullah, Z. and Li, Z., PyOD: A Python Toolbox for Scalable Outlier Detection. *Journal of Machine Learning Research*, 20, pp.1-7.

.. [#Zhao2020Automating] Zhao, Y., Rossi, R.A. and Akoglu, L., 2021. Automatic Unsupervised Outlier Model Selection. *Advances in Neural Information Processing Systems*.

.. [#Zhao2021SUOD] Zhao, Y., Hu, X., Cheng, C., Wang, C., Wan, C., Wang, W., Yang, J., Bai, H., Li, Z., Xiao, C. and Wang, Y., 2021. SUOD: Accelerating Large-scale Unsupervised Heterogeneous Outlier Detection. *Proceedings of Machine Learning and Systems (MLSys)*.

.. [#Zhao2021TOD] Zhao, Y., Chen, G.H. and Jia, Z., 2022. TOD: GPU-accelerated Outlier Detection via Tensor Operations. *Proceedings of the VLDB Endowment*, 16(3), pp.546-560. Presented at VLDB 2023.

.. [#Zhang2025LogSAD] Zhang, J., Wang, G., Jin, Y. and Huang, D., 2025. Towards Training-free Anomaly Detection with Vision and Language Foundation Models. In *CVPR 2025*.

.. [#Zhao2022ELECT] Zhao, Y., Zhang, S. and Akoglu, L., 2022. Toward Unsupervised Outlier Model Selection. *ICDM*.

.. [#Zhao2023ADMoE] Zhao, Y., Zheng, G., Mukherjee, S., McCann, R. and Awadallah, A., 2023. ADMoE: Anomaly Detection with Mixture-of-Experts from Noisy Labels. *AAAI*.

.. [#Zhao2024HPOD] Zhao, Y. and Akoglu, L., 2024. HPOD: Hyperparameter Optimization for Unsupervised Outlier Detection. *AutoML*.

.. [#Zheng2026DPDGAD] Zheng, J., Liu, J., Cao, J., Wang, X., Yang, H. and Chen, Y., 2026. DP-DGAD: A Generalist Dynamic Graph Anomaly Detector with Dynamic Prototypes. *WWW*.

.. [#Zheng2026OwlEye] Zheng, L., Fu, D., Li, Z. and He, J., 2026. OwlEye: Zero-Shot Learner for Cross-Domain Graph Data Anomaly Detection. *ICLR*.

.. [#Zheng2026Theoretical] Zheng, Q.C., Zhang, S.Q., Lyu, S.H., Jiang, Y. and Zhou, Z.H., 2026. Theoretical Investigation on Inductive Bias of Isolation Forest. *ICML*.

.. [#Zhou2019AnomalyNet] Zhou, J.T., Du, J., Zhu, H., Peng, X., Liu, Y. and Goh, R.S.M., 2019. AnomalyNet: An anomaly detection network for video surveillance. *IEEE Transactions on Information Forensics and Security*.

.. [#Zhou2021Feature] Zhou, Y., Song, X., Zhang, Y., Liu, F., Zhu, C., & Liu, L. (2021). Feature encoding with autoencoders for weakly supervised anomaly detection. IEEE Transactions on Neural Networks and Learning Systems, 33(6), 2454-2465.

.. [#Zhou2024AnomalyCLIP] Zhou, Q., Pang, G., Tian, Y., He, S. and Chen, J., 2024. AnomalyCLIP: Object-agnostic Prompt Learning for Zero-shot Anomaly Detection. *ICLR*.

.. [#Zhou2025Can] Zhou, Z. and Yu, R., 2025. Can LLMs Understand Time Series Anomalies? *ICLR*.

.. [#Zhou2026mTSBench] Zhou, X., Brif, C. and Lourentzou, I., 2026. mTSBench: Benchmarking Multivariate Time Series Anomaly Detection and Model Selection at Scale. *Transactions on Machine Learning Research*.

.. [#Zhu2019Tripartite] Zhu, Y. and Yang, K., 2019. Tripartite Active Learning for Interactive Anomaly Discovery. *IEEE Access*.

.. [#Zhu2024Advancing] Zhu, L., Wang, L., Raj, A., Gedeon, T. and Chen, C., 2024. Advancing Video Anomaly Detection: A Concise Review and a New Dataset. *NeurIPS*.

.. [#Zhu2025Foundation] Zhu, J., Wang, C., Pang, G. and Wu, P., 2025. Foundation Models in Visual Anomaly Detection: Advances, Challenges, and Applications. *ICCV*.

.. [#Zhu2026When] Zhu, X., Carpentier, L. and Verbeke, M., 2026. When Foundation Models are One-Liners: Limitations and Future Directions for Time Series Anomaly Detection. *ICLR*.

.. [#Zimek2012A] Zimek, A., Schubert, E. and Kriegel, H.P., 2012. A survey on unsupervised outlier detection in high‐dimensional numerical data. *Statistical Analysis and Data Mining: The ASA Data Science Journal*\ , 5(5), pp.363-387.

.. [#Zimek2014Ensembles] Zimek, A., Campello, R.J. and Sander, J., 2014. Ensembles for unsupervised outlier detection: challenges and research questions a position paper. *ACM Sigkdd Explorations Newsletter*\ , 15(1), pp.11-22.

.. [#Zong2018Deep] Zong, B., Song, Q., Min, M.R., Cheng, W., Lumezanu, C., Cho, D. and Chen, H., 2018. Deep autoencoding gaussian mixture model for unsupervised anomaly detection. International Conference on Learning Representations (ICLR).

.. [#Wang2023Drift] Wang, C., Zhuang, Z., Qi, Q., Wang, J., Wang, X., Sun, H., & Liao, J. (2023). Drift doesn't matter: dynamic decomposition with diffusion reconstruction for unstable multivariate time series anomaly detection. Advances in Neural Information Processing Systems, 36.

.. [#Zou2022SPottheDifference] Zou, Y., Jeong, J., Pemula, L., Zhang, D. and Dabeer, O., 2022. SPot-the-Difference Self-Supervised Pre-training for Anomaly Detection and Segmentation. *ECCV*.
