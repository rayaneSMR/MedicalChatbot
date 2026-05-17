"""Phase 2 — OpenFDA, PubMed et RAG pour RHealth."""

import re
from typing import Any

import requests

COMMON_DRUGS = [
    "paracetamol", "acetaminophen", "ibuprofen", "aspirin",
    "amoxicillin", "penicillin", "metformin", "omeprazole",
    "vitamin", "antibiotic", "antiviral",
]

def search_openfda_drug(drug_name: str) -> dict:
    """OpenFDA — gratuit, sans cle API."""
    base_url = "https://api.fda.gov/drug/label.json"
    params = {"search": drug_name, "limit": 1}

    try:
        response = requests.get(base_url, params=params, timeout=15)
        data = response.json()

        if "results" not in data:
            return {"found": False, "error": "Drug not found in FDA database"}

        result = data["results"][0]
        return {
            "found": True,
            "drug_name": drug_name.title(),
            "purpose": (
                result.get("purpose", ["Not listed"])[0][:300]
                if result.get("purpose")
                else "Not listed"
            ),
            "warnings": (
                result.get("warnings", ["Not listed"])[0][:400]
                if result.get("warnings")
                else "Not listed"
            ),
            "pediatric_use": (
                result.get("pediatric_use", ["Not listed"])[0][:400]
                if result.get("pediatric_use")
                else "Not listed"
            ),
        }
    except Exception as e:
        return {"found": False, "error": str(e)}


def search_pubmed(query: str, max_results: int = 3) -> list[dict]:
    """PubMed (NCBI E-utilities) — gratuit, sans cle API."""
    search_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    search_params = {
        "db": "pubmed",
        "term": query,
        "retmax": max_results,
        "retmode": "json",
    }

    try:
        search_response = requests.get(search_url, params=search_params, timeout=15)
        id_list = search_response.json().get("esearchresult", {}).get("idlist", [])

        if not id_list:
            return [{"title": "No results found", "abstract": "", "url": ""}]

        fetch_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
        fetch_params = {
            "db": "pubmed",
            "id": ",".join(id_list),
            "retmode": "xml",
            "rettype": "abstract",
        }
        xml_text = requests.get(fetch_url, params=fetch_params, timeout=15).text

        titles = re.findall(r"<ArticleTitle>(.*?)</ArticleTitle>", xml_text, re.DOTALL)
        abstracts = re.findall(
            r"<AbstractText.*?>(.*?)</AbstractText>", xml_text, re.DOTALL
        )
        pmids = re.findall(r'<PMID Version="1">(.*?)</PMID>', xml_text)

        papers = []
        for i in range(min(len(titles), max_results)):
            papers.append({
                "title": titles[i] if i < len(titles) else "Unknown",
                "abstract": abstracts[i][:400] if i < len(abstracts) else "No abstract",
                "url": (
                    f"https://pubmed.ncbi.nlm.nih.gov/{pmids[i]}/"
                    if i < len(pmids)
                    else ""
                ),
            })
        return papers

    except Exception as e:
        return [{"title": f"Error: {str(e)}", "abstract": "", "url": ""}]


def detect_drug(query: str) -> str | None:
    query_lower = query.lower()
    for drug in COMMON_DRUGS:
        if drug in query_lower:
            return "acetaminophen" if drug == "paracetamol" else drug
    return None


def fetch_rag_context(user_question: str, pubmed_max: int = 2) -> dict[str, Any]:
    """Recupere OpenFDA (si medicament) + articles PubMed."""
    context_parts: list[str] = []
    drug_info = None
    drug_name = detect_drug(user_question)

    if drug_name:
        drug_info = search_openfda_drug(drug_name)
        if drug_info.get("found"):
            context_parts.append(
                f"FDA Database Info for {drug_name.title()}:\n"
                f"Purpose: {drug_info['purpose']}\n"
                f"Warnings: {drug_info['warnings']}\n"
                f"Pediatric Use: {drug_info['pediatric_use']}"
            )

    papers = search_pubmed(user_question, max_results=pubmed_max)
    if papers and papers[0]["title"] != "No results found":
        paper_ctx = "Recent Medical Research:\n"
        for p in papers:
            paper_ctx += f"- {p['title']}: {p['abstract'][:200]}\n"
        context_parts.append(paper_ctx)

    return {
        "drug_name": drug_name,
        "drug_info": drug_info,
        "papers": papers,
        "context_parts": context_parts,
    }


def build_enriched_prompt(user_question: str, context_parts: list[str]) -> str:
    if not context_parts:
        return user_question

    context_block = "\n\n".join(context_parts)
    return (
        f"=== REAL MEDICAL DATA (use this to ground your answer) ===\n"
        f"{context_block}\n"
        f"========================================================\n\n"
        f"User question: {user_question}\n\n"
        f"Please answer using the real data above when relevant."
    )
