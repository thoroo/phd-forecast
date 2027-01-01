import json
from pathlib import Path
from urllib.request import Request, urlopen


OSV_QUERY_BATCH = "https://api.osv.dev/v1/querybatch"


def fetch_results(queries):
    request = Request(
        OSV_QUERY_BATCH,
        data=json.dumps({"queries": queries}).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urlopen(request, timeout=30) as response:
        results = json.load(response)["results"]
    if len(results) != len(queries):
        raise ValueError("OSV returned an incomplete batch")
    return results


def main():
    packages = json.loads(Path("renv.lock").read_text(encoding="utf-8"))["Packages"]
    queries = [
        {"package": {"name": name, "ecosystem": "CRAN"}, "version": record["Version"]}
        for name, record in packages.items()
        if record.get("Source") == "Repository" and record.get("Repository") == "CRAN"
    ]
    if not queries:
        raise ValueError("No CRAN packages found in renv.lock")

    findings = set()
    pending = queries
    while pending:
        next_page = []
        for query, result in zip(pending, fetch_results(pending), strict=True):
            name, version = query["package"]["name"], query["version"]
            for advisory in result.get("vulns", []):
                findings.add((name, version, advisory["id"]))
            token = result.get("next_page_token")
            if token:
                next_page.append({**query, "page_token": token})
        pending = next_page

    print(f"OSV matched {len(findings)} advisories across {len(queries)} locked CRAN packages.")
    if len(queries) != len(packages):
        print(f"Skipped {len(packages) - len(queries)} entries from other sources.")
    for name, version, advisory in sorted(findings):
        print(f"- `{name} {version}`: [{advisory}](https://osv.dev/vulnerability/{advisory})")


if __name__ == "__main__":
    main()
