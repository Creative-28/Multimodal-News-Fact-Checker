from factcheck.common.report import Report
from factcheck.procedure.variants.qa_based.full_qa import FullQA
from factcheck.prompts.prompts import PoseQuestionsPrompt
from factcheck.utils.parsing import find_code_span


class NoInterpretation(FullQA):
    """FullQA but without interpretation."""

    def _pose_questions(self, no_of_questions: int, doc: Report) -> list[str]:
        """Generates some questions that needs to be answered during the fact-check."""
        prompt = PoseQuestionsPrompt(doc, n_questions=no_of_questions, interpret=False)
        response = self.llm.generate(prompt)
        # Extract the questions
        questions = find_code_span(response)
        return questions
