from typing import TypedDict, Optional, List, Dict, Any


class GraphState(TypedDict):

    question: str
    intent: Optional[str]
    schema: Optional[Dict[str, Any]]
    context: Optional[Dict[str, Any]]
    mongo_query: Optional[Dict[str, Any]]
    validated_query: Optional[Dict[str, Any]]
    query_result: Optional[List[Dict[str, Any]]]
    kpis: Optional[Dict[str, Any]]
    statistics: Optional[Dict[str, Any]]
    insights: Optional[List[str]]
    chart_type: Optional[str]
    chart: Optional[Dict[str, Any]]
    response: Optional[Dict[str, Any]]

