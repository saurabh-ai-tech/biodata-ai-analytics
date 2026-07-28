from app.agents.intent_agent import intent_agent
from app.agents.schema_agent import schema_agent
from app.agents.context_agent import context_agent
from app.agents.query_generation_agent import query_generation_agent
from app.agents.query_validation_agent import query_validation_agent
from app.services.query_executor import query_executor
from app.services.analytics_engine import analytics_engine
from app.services.kpi_generator import kpi_generator
from app.services.statistics_engine import statistics_engine
from app.services.insight_generator import insight_generator
from app.services.chart_selector import chart_selector
from app.services.visualization_generator import visualization_generator
from app.response.response_formatter import response_formatter


async def intent_node(state):
    return {
        "intent": await intent_agent.classify(
            state["question"]
        )
    }


async def schema_node(state):
    return {
        "schema": await schema_agent.execute()
    }


async def context_node(state):
    return {
        "context": await context_agent.execute(state)
    }


async def query_generation_node(state):
    query = await query_generation_agent.generate(
        question=state["question"],
        schema=state["schema"]
    )
    return {
        "mongo_query": query
    }


async def query_validation_node(state):
    result = await query_validation_agent.validate(
        schema=state["schema"],
        query=state["mongo_query"],
    )
    if not result["valid"]:
        raise Exception(result["reason"])
    return {
        "validated_query": result["query"]
    }


async def query_executor_node(state):
    result = await query_executor.execute(
        state["validated_query"]
    )
    return {
        "query_result": result
    }


async def analytics_node(state):
    analytics = analytics_engine.generate(
        state["query_result"]
    )
    return {
        "analytics": analytics
    }


async def kpi_node(state):
    return {
        "kpis": kpi_generator.generate(
            state["query_result"]
        )
    }


async def statistics_node(state):
    return {
        "statistics": statistics_engine.generate(
            state["query_result"]
        )
    }


async def insight_node(state):
    return {
        "insights": insight_generator.generate(
            state["kpis"],
            state["statistics"]
        )
    }


async def visualization_node(state):
    chart_type = chart_selector.select(
        state["query_result"],
        state["statistics"],
    )
    chart = visualization_generator.generate(
        state["query_result"],
        state["statistics"],
    )
    return {
        "chart_type": chart_type,
        "chart": chart
    }

async def response_node(state):

    return {
        "response": response_formatter.format(state)
    }