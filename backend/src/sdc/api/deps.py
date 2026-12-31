from fastapi import Request

from sdc.llm import LLMClient


def get_graph(request: Request):
    return request.app.state.graph


def get_llm(request: Request) -> LLMClient:
    return request.app.state.llm
