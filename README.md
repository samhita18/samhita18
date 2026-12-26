# Hi, I'm Hari Samhita!

**AI/ML undergraduate at VIT Chennai** · B.Tech CSE (AI & ML), graduating 2027

I build machine-learning systems and like asking whether they actually work: whether a model's gain is real, whether its explanation can be trusted, and whether an LLM's answer is grounded in data. Recent work spans retrieval with citations, multi-agent LLM systems, knowledge graphs, and careful evaluation of ML models.

---

### Selected projects

**[RBI Regulatory Q&A](https://github.com/samhita18/rbi-regulatory-qa)**: Ask questions about the RBI's 368 Master Directions and get answers that quote the exact paragraph. Every quote is checked against the source, and it refuses when nothing supports an answer. On the held-out test set it answered 80 of 85 answerable questions, 75 of them correctly (93.8% when it answers), and refused all 25 out-of-scope ones. *FastAPI · BM25 · bge-small · Groq · Docker*

**[Fresh grocery restocking with RL](https://github.com/samhita18/fresh-restock-rl)**: A PPO agent decides when to send a delivery truck and what to load, using real demand data and a simulated store. On 122 stores it never saw, it earned 6.5% more than fixed delivery days and 1.1% more than the best tuned rule (5 seeds). *PyTorch · FastAPI · React · GitHub Actions*

**[LexGate: legal statute identification](https://github.com/samhita18/lexgate)**: Predicts which IPC sections apply to an Indian criminal judgment (IL-TUR, 13,019 test cases): Hit@1 0.670, Recall@10 0.745. A calibrated abstention layer auto-accepts 67.6% of cases at a 20% error target, with 19.3% actual error on test. *scikit-learn · isotonic calibration · conformal prediction*

**[Himalayan snow forecasting with a spatio-temporal GNN](https://github.com/samhita18/himalayan-snow-stgnn)**: Forecasts next month's snow/ice cover for 1 km patches around the Gangotri glacier from 997 Sentinel-2 scenes. LSTM + GraphSAGE reaches R² 0.706 on an unseen 2025–26 test period; spatial context helps, but it only ties a strong gradient-boosting baseline. *PyTorch · scikit-learn · Sentinel-2 · NASA POWER*

**[Customer Growth Analytics](https://github.com/samhita18/customer-growth-analytics)**: 1.47M real grocery transactions from 2,469 households: SQL warehouse, RFM segments, retention, a churn-risk model and a matched causal evaluation of marketing campaigns (lift about $0 once targeting is accounted for). *SQL (DuckDB) · pandas · scikit-learn · Power BI · GitHub Actions*

**[Label construction in bank failure prediction](https://github.com/samhita18/bank-failure-label-construction)**: Do flexible models beat logistic regression because the data are nonlinear, or because they can see the rule that built the label? On 7,760 US banks (36 quarters of FFIEC Call Reports + FDIC failures), a boosted model's "gain" on a constructed stress label grows from 0% to ~100% as more of the labelling rule becomes visible, and its top split lands on the label's threshold. On real failures, flexibility adds nothing with 3 ratios but +0.02 AUC with the full balance sheet, through interactions (vs a spline logit, p = 0.001). *Python · scikit-learn · nested CV · DeLong tests*

**[LogPulse: log intelligence platform](https://github.com/samhita18/logpulse)**: Takes any log file, learns its parser with an LLM, detects anomalies, groups them into incidents, forecasts service risk and recommends verified actions. My focus was the incident-intelligence agents (correlation, forecasting, recommendations, advisor). *LangGraph · FastAPI · XGBoost · Next.js* · Bosch hackathon

**[SAP sales knowledge graph](https://github.com/samhita18/sap-sales-knowledge-graph)**: Ask business questions in plain English. An LLM writes Cypher over a Neo4j graph of 2,655 SAP-style entities, fixes its own failing queries, and answers only from the returned rows. *Neo4j · Cypher · Groq (gpt-oss-120b) · Streamlit* · internship POC

**[Explanation Stability Score](https://github.com/samhita18/explanation-stability-score)**: Measures how much SHAP explanations drift under tiny input changes. Similar accuracy can hide very different stability: XGBoost's explanations drift about 20× more than Random Forest's. *SHAP · XGBoost · scikit-learn*

**[GenAI test automation generator](https://github.com/samhita18/genai-test-automation-generator)**: Turns Excel test cases into a compiled Selenium + TestNG project. Rules read the usual wording and an LLM can plan the rest, but it never writes code, and rows it cannot turn into a real test are reported, not faked. In CI, the generated tests catch all 10 bugs planted in a demo portal. *Java · Selenium · TestNG · Apache POI* · **Welldoc Hackathon, 1st place / 100+ teams** (rebuilt since)

---

### Research

- **Springer LNCS (PReMI 2025):** spatio-temporal graph neural networks (ResNet50 + GraphSAGE) for Himalayan glacier melt prediction from Sentinel-2 satellite imagery
- **Indian patent application [202641126103](https://github.com/samhita18/predictive-code-defect-detection) (published):** predictive code defect detection system
- **Indian patent application [202641105609](https://github.com/samhita18/neurological-disorder-detection) (published):** multimodal EEG + neuroimaging system for detecting neurological disorders, using transformer cross-modal attention

### Experience

- **AI Intern, Applexus Technologies (2026):** hybrid GraphRAG retrieval over a knowledge graph, vector search and SQL, with a benchmark comparing retrieval strategies
- **Research Intern, VIT Chennai (2025):** spatio-temporal GNNs on satellite imagery

### Tools

**Languages:** Python · Java · SQL · Cypher · C


**ML:** PyTorch · scikit-learn · conformal prediction · XGBoost · Hugging Face · PyTorch Geometric · SHAP


**LLM / GenAI:** LangGraph · LangChain · RAG / GraphRAG · Groq · Mistral · Ollama


**Data & infra:** DuckDB · Power BI · Neo4j · Pinecone · PostgreSQL · SQLite · FastAPI · Streamlit · Docker · GitHub Actions

---

[LinkedIn](https://linkedin.com/in/harisamhita) · [Email](mailto:hari.samhita18@gmail.com)
