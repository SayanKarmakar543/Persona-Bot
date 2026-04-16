from agents import trace, gen_trace_id


class AgentTrace:
    @staticmethod
    def start(name: str):
        return trace(workflow_name=name, trace_id=gen_trace_id())
