CREATE TABLE IF NOT EXISTS fr_citations (
    cit_id VARCHAR PRIMARY KEY,
    fr_paper_id VARCHAR,
    en_paper_id VARCHAR,
    fr_section VARCHAR, 
    fr_passage VARCHAR,
    citation_marker VARCHAR,
    is_empirical_candidate BOOLEAN
);

CREATE TABLE IF NOT EXISTS doc_views (
    en_paper_id VARCHAR PRIMARY KEY,
        view_truncated_json JSON,
        view_full_json JSON,
        tables_markdown_json JSON, 
        text_status VARCHAR
);

CREATE TABLE IF NOT EXISTS gold_pc_links(
    cit_id VARCHAR,
    annotator_id VARCHAR,
    view_type VARCHAR,
    target_status VARCHAR,
    target_spans JSON,
    claim_P VARCHAR,
    conditions_C_json JSON,
    relation_cf VARCHAR,
    fidelity_fact VARCHAR,
    fidelity_scope VARCHAR,
    mutation_type VARCHAR
);

CREATE TABLE IF NOT EXISTS counterfactuals(
    cf_id VARCHAR PRIMARY KEY,
    cit_id VARCHAR,
    perturbed_dim VARCHAR,
    variant_type VARCHAR,
    fr_cf_passage VARCHAR,
    expected_entailment BOOLEAN,
    human_verified BOOLEAN
);

CREATE TABLE IF NOT EXISTS processed (
    full_id VARCHAR PRIMARY KEY,
    title VARCHAR,
    year INTEGER,
    authors JSON,
    booktitle VARCHAR,
    venue VARCHAR,
    volume VARCHAR,
    processed JSON
);