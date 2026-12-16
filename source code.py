from pocketflow import Node, Flow
from dify_client import call_dify


class AskDifyNode(Node):
    def prep(self, shared):
        return shared["question"]

    def exec(self, question):
        return call_dify(question)

    def post(self, shared, prep_res, exec_res):
        shared["answer"] = exec_res
        return "default"


if __name__ == "__main__":
    shared = {"question": "Explain what PocketFlow is in one sentence."}
    flow = Flow(start=AskDifyNode())
    flow.run(shared)
    print("Answer:", shared["answer"])
