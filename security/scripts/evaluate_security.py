import json
import sys
import os

POLICY_FILE = "security/policies/severity-policy.json"

def load_policy():
    with open(POLICY_FILE) as f:
        return json.load(f)
    
def count_severity(file_path):
    if not os.path.exists(file_path):
        return {}
    
    with open(file_path) as f:
        data = json.load(f)

    counts = {}

    # this is where generic parsing logic are made...
    if isinstance(data, dict):
        vulnerabilities = data.get("Results", []) or data.get("matches", [])
    else:
        vulnerabilities = data

    for item in vulnerabilities:
        severity = item.get("Severity") or item.get("severity") or "UNKNOWN"
        counts[severity] = counts.get(severity, 0) + 1

    return counts

def main():
    policy = load_policy()

    files = [
        "reports/gitleaks.json",
        "reports/semgrep.json",
        "reports/trivy-fs.json",
        "reports/grype.json",
        "reports/trivy-image.json",
        "reports/zap.json"
    ]

    total_counts = {}

    for file in files:
        counts = count_severity(file)
        for sev, count in counts.items():
            total_counts[sev] = total_counts.get(sev, 0) + count

        print("Aggregated Severity Counts:", total_counts)

        for severity in policy["block_on"]:
            if total_counts.get(severity, 0) > 0:
                print(f"Block due to {severity} vulnerabilities")
                sys.exit(1)

        print("Security Gate Passed")
        sys.exit(0)


if __name__ == "__main__":
    main()


