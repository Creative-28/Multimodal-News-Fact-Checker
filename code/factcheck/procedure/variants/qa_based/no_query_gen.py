from factcheck.common import Report, Action
from factcheck.tools import WebSearch
from factcheck.procedure.variants.qa_based.full_qa import FullQA


class NoQueryGeneration(FullQA):
    """FullQA but using the questions as search queries directly (instead of generating some)."""

    def propose_queries_for_question(self, question: str, doc: Report) -> list[Action]:
        return [WebSearch(f'"{question}"')]
