
import time
from datetime import datetime

from database.db import save_log


class AgentLogger:

    def __init__(self):

        self.logs = []


    def log_execution(
        self,
        tool_name,
        input_data,
        status,
        output=None,
        error=None,
        duration=0
    ):

        log = {

            "timestamp": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),

            "tool_name": tool_name,
            "input": input_data,
            "status": status,
            "output": output,
            "error": error,
            "duration": round(duration, 4)

        }

        self.logs.append(log)

        save_log(log)

        return log


    def execute_tool(self, tool_name, tool_function, **kwargs):

        start_time = time.perf_counter()

        try:

            result = tool_function(**kwargs)

            duration = time.perf_counter() - start_time

            self.log_execution(
                tool_name=tool_name,
                input_data=kwargs,
                status="SUCCESS",
                output=result,
                duration=duration
            )

            return result

        except Exception as e:

            duration = time.perf_counter() - start_time

            self.log_execution(
                tool_name=tool_name,
                input_data=kwargs,
                status="FAILED",
                error=str(e),
                duration=duration
            )

            raise


    def get_logs(self):

        return self.logs
