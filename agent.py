import json

from groq import Groq

from config import GROQ_API_KEY, GROQ_MODEL, MAX_AGENT_STEPS

from tools.business_tools import (
    customer_lookup,
    order_lookup,
    delivery_tracker
)

from monitoring.logger import AgentLogger
from monitoring.detector import FailureDetector


class AgentWatch:
    def __init__(self):
        if not GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY is missing in .env")

        self.client = Groq(api_key=GROQ_API_KEY)

        self.logger = AgentLogger()
        self.detector = FailureDetector()

        self.tools = {
            "customer_lookup": customer_lookup,
            "order_lookup": order_lookup,
            "delivery_tracker": delivery_tracker
        }

        self.tool_definitions = [
            {
                "type": "function",
                "function": {
                    "name": "customer_lookup",
                    "description": "Find customer information using customer ID.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "customer_id": {"type": "string"}
                        },
                        "required": ["customer_id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "order_lookup",
                    "description": "Find customer order information using customer ID.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "customer_id": {"type": "string"}
                        },
                        "required": ["customer_id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "delivery_tracker",
                    "description": "Check delivery status using order ID.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "order_id": {"type": "string"}
                        },
                        "required": ["order_id"]
                    }
                }
            }
        ]

    def run(self, user_task):
        messages = [
            {
                "role": "system",
                "content": """
                You are a customer support AI agent.

                Use the available tools to answer customer questions.

                Follow this order when appropriate:
                1. Find customer information.
                2. Find their order.
                3. Check delivery status.

                Never invent information.
                If a tool fails, explain the problem.
                Do not repeatedly call a failed tool.
                """
            },
            {
                "role": "user",
                "content": user_task
            }
        ]

        for step in range(MAX_AGENT_STEPS):

            response = self.client.chat.completions.create(
                model=GROQ_MODEL,
                messages=messages,
                tools=self.tool_definitions,
                tool_choice="auto",
                temperature=0.2
            )

            assistant_message = response.choices[0].message

            messages.append(
                assistant_message.model_dump(exclude_none=True)
            )

            if not assistant_message.tool_calls:
                return assistant_message.content or "Task completed."

            for tool_call in assistant_message.tool_calls:

                function_name = tool_call.function.name

                try:
                    arguments = json.loads(
                        tool_call.function.arguments or "{}"
                    )

                    if function_name not in self.tools:
                        raise ValueError("Unknown tool requested")

                    result = self.logger.execute_tool(
                        tool_name=function_name,
                        tool_function=self.tools[function_name],
                        **arguments
                    )

                    tool_result = {
                        "success": True,
                        "result": result
                    }

                except Exception as e:
                    tool_result = {
                        "success": False,
                        "error": str(e)
                    }

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(tool_result, default=str)
                })

            if self.detector.should_stop(self.logger.get_logs()):
                return (
                    "Agent execution stopped because AgentWatch "
                    "detected repeated calls or consecutive failures."
                )

        return (
            "Maximum agent execution steps reached. "
            "AgentWatch stopped further execution."
        )

    def explain_failures(self):

        logs = self.logger.get_logs()
        report = self.detector.analyze(logs)

        if report["failed_calls"] == 0 and not report["repeated_calls"]:
            return "No tool execution failures detected."

        prompt = f"""
        Analyze this AI agent monitoring report.

        Identify:
        1. What failed?
        2. Why did it fail?
        3. What impact did it have?
        4. What could prevent this failure?

        Clearly distinguish observed facts from possible causes.

        Monitoring report:
        {json.dumps(report, indent=2)}

        Execution logs:
        {json.dumps(logs, indent=2, default=str)}
        """

        response = self.client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2
        )

        return response.choices[0].message.content