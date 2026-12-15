#!/usr/bin/env python3
"""Minimal Jira REST client for the create-jira-ticket skill (stdlib only).

Auth, from environment variables (never pass secrets as arguments):
  JIRA_BASE_URL                 e.g. https://yourcompany.atlassian.net
  JIRA_EMAIL + JIRA_API_TOKEN   Jira Cloud (basic auth)
  JIRA_PAT                      Jira Server / Data Center (bearer token)

Commands:
  search JQL [--max N]          list matching issues (duplicate check)
  meta PROJECT                  list issue types for a project
  create --project --type --summary --description-file [options] [--dry-run]
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request


def _env(name: str) -> str | None:
    value = os.environ.get(name, "").strip()
    return value or None


def _config() -> tuple[str, dict[str, str]]:
    base = _env("JIRA_BASE_URL")
    if not base:
        sys.exit("JIRA_BASE_URL is not set.")
    headers = {"Accept": "application/json", "Content-Type": "application/json"}
    pat, email, token = _env("JIRA_PAT"), _env("JIRA_EMAIL"), _env("JIRA_API_TOKEN")
    if pat:
        headers["Authorization"] = f"Bearer {pat}"
    elif email and token:
        raw = base64.b64encode(f"{email}:{token}".encode()).decode()
        headers["Authorization"] = f"Basic {raw}"
    else:
        sys.exit("Set JIRA_EMAIL and JIRA_API_TOKEN (Cloud) or JIRA_PAT (Server/DC).")
    return base.rstrip("/"), headers


def _request(method: str, path: str, body: dict | None = None) -> dict:
    base, headers = _config()
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(base + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            text = resp.read().decode() or "{}"
            return json.loads(text)
    except urllib.error.HTTPError as err:
        detail = err.read().decode(errors="replace")[:2000]
        sys.exit(f"Jira API {method} {path} failed: HTTP {err.code}\n{detail}")
    except urllib.error.URLError as err:
        sys.exit(f"Could not reach Jira at {base}: {err.reason}")


def _is_cloud() -> bool:
    base = _env("JIRA_BASE_URL") or ""
    return ".atlassian.net" in base or (bool(_env("JIRA_API_TOKEN")) and not _env("JIRA_PAT"))


def cmd_search(args: argparse.Namespace) -> None:
    fields = "summary,status,issuetype,priority,assignee"
    query = urllib.parse.urlencode({"jql": args.jql, "maxResults": args.max, "fields": fields})
    # Jira Cloud retired /rest/api/2/search; Server/DC only has it.
    path = "/rest/api/3/search/jql" if _is_cloud() else "/rest/api/2/search"
    result = _request("GET", f"{path}?{query}")
    issues = result.get("issues", [])
    if not issues:
        print("No matching issues.")
        return
    for issue in issues:
        f = issue.get("fields", {})
        status = (f.get("status") or {}).get("name", "?")
        itype = (f.get("issuetype") or {}).get("name", "?")
        print(f"{issue['key']:<12} [{itype} / {status}] {f.get('summary', '')}")


def cmd_meta(args: argparse.Namespace) -> None:
    project = _request("GET", f"/rest/api/2/project/{urllib.parse.quote(args.project)}")
    print(f"{project.get('key')}  {project.get('name')}")
    for itype in project.get("issueTypes", []):
        sub = " (subtask)" if itype.get("subtask") else ""
        print(f"  - {itype['name']}{sub}")
    components = project.get("components", [])
    if components:
        print("Components: " + ", ".join(c["name"] for c in components))


def _split(value: str | None) -> list[str]:
    return [v.strip() for v in (value or "").split(",") if v.strip()]


def cmd_create(args: argparse.Namespace) -> None:
    with open(args.description_file, encoding="utf-8") as fh:
        description = fh.read()

    fields: dict = {
        "project": {"key": args.project},
        "issuetype": {"name": args.type},
        "summary": args.summary,
        "description": description,
    }
    if args.priority:
        fields["priority"] = {"name": args.priority}
    if args.labels:
        fields["labels"] = [label.replace(" ", "-") for label in _split(args.labels)]
    if args.components:
        fields["components"] = [{"name": c} for c in _split(args.components)]
    if args.parent:
        fields["parent"] = {"key": args.parent}
    if args.assignee_account_id:
        fields["assignee"] = {"accountId": args.assignee_account_id}
    if args.extra_fields:
        fields.update(json.loads(args.extra_fields))

    payload = {"fields": fields}
    if args.dry_run:
        print(json.dumps(payload, indent=2))
        print("\n(dry run: nothing was created)")
        return

    result = _request("POST", "/rest/api/2/issue", payload)
    key = result.get("key")
    base, _ = _config()
    print(f"Created {key}: {base}/browse/{key}")

    for link in args.link or []:
        link_type, _, target = link.partition(":")
        if not target:
            sys.exit(f"Bad --link '{link}', expected TYPE:KEY e.g. Blocks:PAY-12")
        _request(
            "POST",
            "/rest/api/2/issueLink",
            {"type": {"name": link_type}, "outwardIssue": {"key": target}, "inwardIssue": {"key": key}},
        )
        print(f"Linked {key} -[{link_type}]-> {target}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    p_search = sub.add_parser("search", help="search issues with JQL")
    p_search.add_argument("jql")
    p_search.add_argument("--max", type=int, default=20)
    p_search.set_defaults(func=cmd_search)

    p_meta = sub.add_parser("meta", help="show a project's issue types and components")
    p_meta.add_argument("project")
    p_meta.set_defaults(func=cmd_meta)

    p_create = sub.add_parser("create", help="create an issue")
    p_create.add_argument("--project", required=True)
    p_create.add_argument("--type", required=True, help="issue type name, e.g. Story, Task, Bug, Epic")
    p_create.add_argument("--summary", required=True)
    p_create.add_argument("--description-file", required=True, help="file with Jira wiki markup")
    p_create.add_argument("--priority")
    p_create.add_argument("--labels", help="comma-separated")
    p_create.add_argument("--components", help="comma-separated")
    p_create.add_argument("--parent", help="parent epic/issue key")
    p_create.add_argument("--assignee-account-id")
    p_create.add_argument("--link", action="append", help="TYPE:KEY, e.g. Blocks:PAY-12 (repeatable)")
    p_create.add_argument("--extra-fields", help="JSON object merged into fields, e.g. '{\"customfield_10016\": 3}'")
    p_create.add_argument("--dry-run", action="store_true")
    p_create.set_defaults(func=cmd_create)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
