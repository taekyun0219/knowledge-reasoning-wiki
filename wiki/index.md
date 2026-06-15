---
id: "index-home"
title: "Knowledge-Enhanced LLM Reasoning Wiki"
type: "index"
status: "reviewed"
tags: ["index", "knowledge-graph", "llm-reasoning"]
sources: []
related: ["concept-knowledge-graph", "concept-knowledge-based-learning", "concept-llm-reasoning", "concept-kgqa", "concept-graph-rag", "concept-knowledge-graph-completion", "concept-temporal-kg", "concept-neuro-symbolic-reasoning", "concept-agentic-planning", "concept-factuality"]
updated_at: "2026-06-14"
one_line: "2022–2026 공개 문헌을 기반으로 지식 그래프와 LLM 추론의 연결을 정리한 연구 Wiki."
---

# Knowledge-Enhanced LLM Reasoning Wiki

## 목적

Knowledge Graph, Knowledge-based Learning, LLM Reasoning 연구를 논문과 개념의
관계로 탐색하고, Wiki Agent가 이 근거를 먼저 검색해 답변하도록 만든다.

## 현재 상태

- 논문: **67편**
- 개념: **10개**
- 연도: 2022 (10), 2023 (9), 2024 (18), 2025 (19), 2026 (11)
- 분류: core 46, adjacent 14, background 7
- 발표 유형: poster 6, spotlight 1, not-specified 60
- Validation: `python3 hooks/validate_wiki.py`

## 학회별 수록

- AAAI: 6편
- ACL: 7편
- CIKM: 2편
- EACL: 3편
- EMNLP: 11편
- ICLR: 7편
- ICML: 2편
- KDD: 2편
- NeurIPS: 5편
- WWW: 22편

## 핵심 개념

- [[concept-knowledge-graph]] — 엔터티와 관계를 그래프 구조로 표현해 사실과 연결 구조를 함께 다루는 지식 표현 방식이다.
- [[concept-knowledge-based-learning]] — 외부 지식, 규칙, 온톨로지 또는 구조화된 관계를 학습 과정에 포함하는 접근이다.
- [[concept-llm-reasoning]] — 언어모델이 중간 상태, 계획, 후보 경로 또는 검증 단계를 사용해 복합 문제를 해결하는 과정이다.
- [[concept-kgqa]] — 자연어 질문을 지식 그래프의 엔터티, 관계, 경로와 연결해 답을 찾는 문제다.
- [[concept-graph-rag]] — 그래프 구조를 활용해 관련 근거를 검색하고 LLM 생성에 공급하는 RAG 접근이다.
- [[concept-knowledge-graph-completion]] — 불완전한 지식 그래프에서 누락된 엔터티 관계를 예측하는 작업이다.
- [[concept-temporal-kg]] — 시간에 따라 달라지는 사실과 관계를 고려하는 지식 그래프 추론이다.
- [[concept-neuro-symbolic-reasoning]] — 신경망의 표현 능력과 규칙·논리·그래프 같은 기호적 구조를 결합하는 추론 방식이다.
- [[concept-agentic-planning]] — LLM Agent가 검색, 행동, 평가, 수정 단계를 반복하며 지식 공간을 탐색하는 방식이다.
- [[concept-factuality]] — 생성된 답변이 근거 사실과 일치하고 그 근거를 추적할 수 있는 성질이다.

## 논문 목록

## 2026
- [[paper-2026-pathmind]] — "PathMind: A Retrieve-Prioritize-Reason Framework for Knowledge Graph Reasoning with Large Language Models", 2026 AAAI (`core`, `not-specified`)
- [[paper-2026-fact-finder]] — "Fact Finder - Enhancing Domain Expertise of Large Language Models by Incorporating Knowledge Graphs", 2026 EACL (`core`, `not-specified`)
- [[paper-2026-wikontic]] — "Wikontic: Constructing Wikidata-Aligned, Ontology-Aware Knowledge Graphs with Large Language Models", 2026 EACL (`adjacent`, `not-specified`)
- [[paper-2026-www-rule-learning-unified]] — "A Unified Framework for Rule Learning: Integrating Commonsense Knowledge from LLMs with Structured Knowledge from Knowledge Graphs", 2026 WWW (`core`, `not-specified`)
- [[paper-2026-www-llm-owl-proofs]] — "Large Language Model for OWL Proofs", 2026 WWW (`core`, `not-specified`)
- [[paper-2026-www-memotime]] — "MemoTime: Memory-Augmented Temporal Knowledge Graph Enhanced Large Language Model Reasoning", 2026 WWW (`core`, `not-specified`)
- [[paper-2026-www-plan-then-retrieve]] — "Plan Then Retrieve: Reinforcement Learning-Guided Complex Reasoning over Knowledge Graphs", 2026 WWW (`core`, `not-specified`)
- [[paper-2026-www-rpo-rag]] — "RPO-RAG: Aligning Small LLMs with Relation-aware Preference Optimization for Knowledge Graph Question Answering", 2026 WWW (`core`, `not-specified`)
- [[paper-2026-www-realm]] — "ReaLM: Residual Quantization Bridges Knowledge Graph Embeddings and Large Language Models", 2026 WWW (`core`, `not-specified`)
- [[paper-2026-www-s-path-rag]] — "S-Path-RAG: Semantic-Aware Shortest-Path Retrieval Augmented Generation for Multi-Hop Knowledge Graph Question Answering", 2026 WWW (`core`, `not-specified`)
- [[paper-2026-www-open-world-kg-rag]] — "Towards Open-World Retrieval-Augmented Generation on Knowledge Graph: A Multi-Agent Collaboration Framework", 2026 WWW (`core`, `not-specified`)
## 2025
- [[paper-2025-fast-think-on-graph]] — "Fast Think-on-Graph: Wider, Deeper and Faster Reasoning of Large Language Model on Knowledge Graph", 2025 AAAI (`core`, `not-specified`)
- [[paper-2025-adaptive-multi-aspect]] — "Harnessing Large Language Models for Knowledge Graph Question Answering via Adaptive Multi-Aspect Retrieval-Augmentation", 2025 AAAI (`core`, `not-specified`)
- [[paper-2025-kg-trustworthy]] — "Can Knowledge Graphs Make Large Language Models More Trustworthy? An Empirical Study Over Open-ended Question Answering", 2025 ACL (`core`, `not-specified`)
- [[paper-2025-fidelis]] — "FiDeLiS: Faithful Reasoning in Large Language Models for Knowledge Graph Question Answering", 2025 ACL (`core`, `not-specified`)
- [[paper-2025-gnn-rag]] — "GNN-RAG: Graph Neural Retrieval for Efficient Large Language Model Reasoning on Knowledge Graphs", 2025 ACL (`core`, `not-specified`)
- [[paper-2025-sakg]] — "SAKG: Structure-Aware Large Language Model Framework for Knowledge Graph Reasoning", 2025 CIKM (`core`, `not-specified`)
- [[paper-2025-judge-and-improve]] — "Judge and Improve: Towards a Better Reasoning of Knowledge Graphs with Large Language Models", 2025 EMNLP (`core`, `not-specified`)
- [[paper-2025-super-relations]] — "Reasoning of Large Language Models over Knowledge Graphs with Super-Relations", 2025 ICLR (`core`, `poster`)
- [[paper-2025-simple-effective-kgrag]] — "Simple is Effective: The Roles of Graphs and Large Language Models in Knowledge-Graph-Based Retrieval-Augmented Generation", 2025 ICLR (`core`, `poster`)
- [[paper-2025-think-on-graph-2]] — "Think-on-Graph 2.0: Deep and Faithful Large Language Model Reasoning with Knowledge-guided Retrieval Augmented Generation", 2025 ICLR (`core`, `poster`)
- [[paper-2025-give]] — "GIVE: Structured Reasoning of Large Language Models with Knowledge Graph Inspired Veracity Extrapolation", 2025 ICML (`core`, `not-specified`)
- [[paper-2025-graph-constrained-reasoning]] — "Graph-constrained Reasoning: Faithful Reasoning on Knowledge Graphs with Large Language Models", 2025 ICML (`core`, `not-specified`)
- [[paper-2025-biomedicine-survey]] — "A Survey on Unifying Large Language Models and Knowledge Graphs for Biomedicine and Healthcare", 2025 KDD (`background`, `not-specified`)
- [[paper-2025-www-lp-dixit]] — "LP-DIXIT: Evaluating Explanations for Link Predictions on Knowledge Graphs using Large Language Models", 2025 WWW (`adjacent`, `not-specified`)
- [[paper-2025-www-logic-aware-kg-reasoning]] — "Logic-Aware Knowledge Graph Reasoning for Structural Sparsity under Large Language Model Supervision", 2025 WWW (`core`, `not-specified`)
- [[paper-2025-www-medrag]] — "MedRAG: Enhancing Retrieval-augmented Generation with Knowledge Graph-Elicited Reasoning for Healthcare Copilot", 2025 WWW (`core`, `not-specified`)
- [[paper-2025-www-paths-over-graph]] — "Paths-over-Graph: Knowledge Graph Empowered Large Language Model Reasoning", 2025 WWW (`core`, `not-specified`)
- [[paper-2025-www-structrag]] — "StructRAG: Structure-Aware RAG Framework with Scholarly Knowledge Graph for Diverse Question Answering", 2025 WWW (`core`, `not-specified`)
- [[paper-2025-www-symagent]] — "SymAgent: A Neural-Symbolic Self-Learning Agent Framework for Complex Reasoning over Knowledge Graphs", 2025 WWW (`core`, `not-specified`)
## 2024
- [[paper-2024-knowledge-graph-prompting]] — "Knowledge Graph Prompting for Multi-Document Question Answering", 2024 AAAI (`core`, `not-specified`)
- [[paper-2024-kg-retrofitting]] — "Mitigating Large Language Model Hallucinations via Autonomous Knowledge Graph-Based Retrofitting", 2024 AAAI (`core`, `not-specified`)
- [[paper-2024-kg-adapter]] — "KG-Adapter: Enabling Knowledge Graph Integration in Large Language Models through Parameter-Efficient Fine-Tuning", 2024 ACL (`adjacent`, `not-specified`)
- [[paper-2024-kg-path-selection]] — "Knowledge Graph-Enhanced Large Language Models via Path Selection", 2024 ACL (`core`, `not-specified`)
- [[paper-2024-mindmap]] — "MindMap: Knowledge Graph Prompting Sparks Graph of Thoughts in Large Language Models", 2024 ACL (`core`, `not-specified`)
- [[paper-2024-edge]] — "EDGE: A Conversational Interface driven by Large Language Models for Educational Knowledge Graphs Exploration", 2024 CIKM (`adjacent`, `not-specified`)
- [[paper-2024-logic-explainer]] — "Enhancing Ethical Explanations of Large Language Models through Iterative Symbolic Refinement", 2024 EACL (`adjacent`, `not-specified`)
- [[paper-2024-new-pipeline-kg-reasoning]] — "A New Pipeline for Knowledge Graph Reasoning Enhanced by Large Language Models Without Fine-Tuning", 2024 EMNLP (`core`, `not-specified`)
- [[paper-2024-learning-to-plan-rag]] — "Learning to Plan for Retrieval-Augmented Large Language Models from Knowledge Graphs", 2024 EMNLP (`core`, `not-specified`)
- [[paper-2024-right-for-right-reasons]] — "Right for Right Reasons: Large Language Models for Verifiable Commonsense Knowledge Graph Question Answering", 2024 EMNLP (`core`, `not-specified`)
- [[paper-2024-think-on-graph]] — "Think-on-Graph: Deep and Responsible Reasoning of Large Language Model on Knowledge Graph", 2024 ICLR (`core`, `poster`)
- [[paper-2024-g-retriever]] — "G-Retriever: Retrieval-Augmented Generation for Textual Graph Understanding and Question Answering", 2024 NeurIPS (`core`, `not-specified`)
- [[paper-2024-knowgpt]] — "KnowGPT: Knowledge Graph based Prompting for Large Language Models", 2024 NeurIPS (`core`, `not-specified`)
- [[paper-2024-plan-on-graph]] — "Plan-on-Graph: Self-Correcting Adaptive Planning of Large Language Model on Knowledge Graphs", 2024 NeurIPS (`core`, `not-specified`)
- [[paper-2024-www-evidence-pattern-kgqa]] — "Enhancing Complex Question Answering over Knowledge Graphs through Evidence Pattern Retrieval", 2024 WWW (`core`, `not-specified`)
- [[paper-2024-www-graphtranslator]] — "GraphTranslator: Aligning Graph Model to Large Language Model for Open-ended Tasks", 2024 WWW (`adjacent`, `not-specified`)
- [[paper-2024-www-kg-reasoning-frontiers]] — "New Frontiers of Knowledge Graph Reasoning: Recent Advances and Future Trends", 2024 WWW (`background`, `not-specified`)
- [[paper-2024-www-local-global-knowledge]] — "Unifying Local and Global Knowledge: Empowering Large Language Models as Political Experts with Knowledge Graphs", 2024 WWW (`core`, `not-specified`)
## 2023
- [[paper-2023-kg-gpt]] — "KG-GPT: A General Framework for Reasoning on Knowledge Graphs Using Large Language Models", 2023 EMNLP (`core`, `not-specified`)
- [[paper-2023-kicgpt]] — "KICGPT: Large Language Model with Knowledge in Context for Knowledge Graph Completion", 2023 EMNLP (`adjacent`, `not-specified`)
- [[paper-2023-rap]] — "Reasoning with Language Model is Planning with World Model", 2023 EMNLP (`background`, `not-specified`)
- [[paper-2023-structgpt]] — "StructGPT: A General Framework for Large Language Model to Reason over Structured Data", 2023 EMNLP (`core`, `not-specified`)
- [[paper-2023-self-consistency]] — "Self-Consistency Improves Chain of Thought Reasoning in Language Models", 2023 ICLR (`background`, `poster`)
- [[paper-2023-tree-of-thoughts]] — "Tree of Thoughts: Deliberate Problem Solving with Large Language Models", 2023 NeurIPS (`background`, `not-specified`)
- [[paper-2023-www-kracl]] — "KRACL: Contrastive Learning with Graph Context Modeling for Sparse Knowledge Graph Completion", 2023 WWW (`adjacent`, `not-specified`)
- [[paper-2023-www-meta-knowledge-extrapolation]] — "Meta-Learning Based Knowledge Extrapolation for Temporal Knowledge Graph", 2023 WWW (`adjacent`, `not-specified`)
- [[paper-2023-www-crosslingual-temporal-kg]] — "Mutually-paced Knowledge Distillation for Cross-lingual Temporal Knowledge Graph Reasoning", 2023 WWW (`adjacent`, `not-specified`)
## 2022
- [[paper-2022-aaai-commonsense-kg-survey]] — "Commonsense Knowledge Reasoning and Generation with Pre-trained Language Models: A Survey", 2022 AAAI (`background`, `not-specified`)
- [[paper-2022-acl-multilingual-kgc]] — "Multilingual Knowledge Graph Completion with Self-Supervised Adaptive Graph Alignment", 2022 ACL (`adjacent`, `not-specified`)
- [[paper-2022-emnlp-drlk]] — "DRLK: Dynamic Hierarchical Reasoning with Language Model and Knowledge Graph for Question Answering", 2022 EMNLP (`core`, `not-specified`)
- [[paper-2022-emnlp-kg-reasoning-odqa]] — "Empowering Language Models with Knowledge Graph Reasoning for Open-Domain Question Answering", 2022 EMNLP (`core`, `not-specified`)
- [[paper-2022-emnlp-unifiedskg]] — "UnifiedSKG: Unifying and Multi-Tasking Structured Knowledge Grounding with Text-to-Text Language Models", 2022 EMNLP (`core`, `not-specified`)
- [[paper-2022-iclr-greaselm]] — "GreaseLM: Graph REASoning Enhanced Language Models", 2022 ICLR (`core`, `spotlight`)
- [[paper-2022-iclr-nodepiece]] — "NodePiece: Compositional and Parameter-Efficient Representations of Large Knowledge Graphs", 2022 ICLR (`adjacent`, `poster`)
- [[paper-2022-kdd-smore]] — "SMORE: Knowledge Graph Completion and Multi-hop Reasoning in Massive Knowledge Graphs", 2022 KDD (`adjacent`, `not-specified`)
- [[paper-2022-neurips-chain-of-thought]] — "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models", 2022 NeurIPS (`background`, `not-specified`)
- [[paper-2022-www-rethinking-gcn-kgc]] — "Rethinking Graph Convolutional Networks in Knowledge Graph Completion", 2022 WWW (`adjacent`, `not-specified`)

## 2026 범위 메모

2026년은 2026-06-14 기준 공식 proceedings 또는 DOI 페이지가 공개된 문헌만
포함한다. 아직 채택·출판 목록이 공개되지 않은 학회는 이후 Source Update
Procedure를 통해 추가한다.

## 발표 유형 메모

`poster`, `spotlight`, `highlight`, `oral`은 학회 공식 페이지에서 확인되는 경우만
기록한다. 학회가 별도의 발표 등급을 운영하지 않거나 공개 메타데이터에서 확인할
수 없는 경우에는 추정하지 않고 `not-specified`로 표시한다.
