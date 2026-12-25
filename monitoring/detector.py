
import json


class FailureDetector:

    def analyze(self, logs):

        failed = [
            log for log in logs
            if log["status"] == "FAILED"
        ]

        successful = [
            log for log in logs
            if log["status"] == "SUCCESS"
        ]

        repeated_calls = {}

        for log in logs:

            signature = (
                log["tool_name"],
                json.dumps(log["input"], sort_keys=True)
            )

            repeated_calls[signature] = (
                repeated_calls.get(signature, 0) + 1
            )

        repeated = [
            {
                "tool": signature[0],
                "input": signature[1],
                "count": count
            }
            for signature, count in repeated_calls.items()
            if count >= 3
        ]

        consecutive_failures = 0

        for log in reversed(logs):

            if log["status"] == "FAILED":
                consecutive_failures += 1
            else:
                break

        return {
            "total_calls": len(logs),
            "successful_calls": len(successful),
            "failed_calls": len(failed),
            "repeated_calls": repeated,
            "consecutive_failures": consecutive_failures,
            "failure_rate": (
                round(len(failed) / len(logs) * 100, 2)
                if logs else 0
            )
        }


    def should_stop(self, logs):

        report = self.analyze(logs)

        if report["consecutive_failures"] >= 3:
            return True

        if report["repeated_calls"]:
            return True

        return False


    def get_alerts(self, logs):

        report = self.analyze(logs)

        alerts = []

        if report["failed_calls"]:

            alerts.append(
                f'{report["failed_calls"]} tool execution(s) failed.'
            )

        if report["repeated_calls"]:

            alerts.append(
                "Repeated identical tool calls detected."
            )

        if report["consecutive_failures"] >= 3:

            alerts.append(
                "Three or more consecutive failures detected."
            )

        return alerts
