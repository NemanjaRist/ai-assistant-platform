from app.schemas.document import DocumentAnalysisRequest


ANALYZE_DOCUMENT_TOOL = {
    "type": "function",
    "function": {
        "name": "analyze_document",
        "description": (
            "Analyze document text and extract its title, "
            "category, summary and keywords."
        ),
        "parameters": DocumentAnalysisRequest.model_json_schema()
    }
}