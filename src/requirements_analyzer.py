import json

class RequirementsAnalyzer:
    """
    Analyzes the provided requirements and returns the answer to the question.
    """

    def __init__(self, llm_service):
        self.llm_service = llm_service

    def analyze(self, job_info: list | dict, question: str) -> str:
        """
        Analyzes the provided requirements and returns the answer to the question.
        """
        return self.llm_service.chat(json.dumps(job_info), question)
