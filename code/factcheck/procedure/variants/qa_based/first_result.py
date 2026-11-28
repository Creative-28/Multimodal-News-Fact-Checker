from factcheck.common import Report
from factcheck.common.misc import WebSource
from factcheck.procedure.variants.qa_based.full_qa import FullQA


class FirstResult(FullQA):
    """FullQA but using always the first result."""

    def answer_question(self,
                        question: str,
                        results: list[WebSource],
                        doc: Report = None) -> (str, WebSource):
        relevant_result = results[0]
        answer = self.attempt_answer_question(question, relevant_result, doc)
        return answer, relevant_result
