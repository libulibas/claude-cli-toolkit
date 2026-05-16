import os, sys
from anthropic import Anthropic
from dotenv import load_dotenv
load_dotenv()
MODEL = "claude-sonnet-4-20250514"

def claude(prompt, system="", max_tokens=2000, tools=None, messages=None):
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        sys.exit("Set ANTHROPIC_API_KEY (copy .env.example to .env).")
    c = Anthropic(api_key=key)
    kw = dict(model=MODEL, max_tokens=max_tokens,
              messages=messages or [{"role": "user", "content": prompt}])
    if system: kw["system"] = system
    if tools: kw["tools"] = tools
    r = c.messages.create(**kw)
    if tools: return r
    return "".join(b.text for b in r.content if b.type == "text")



import argparse

def cmd_explain(a): print(claude(f"Explain this code simply:\n{open(a.file).read()}"))
def cmd_commit(a): print(claude(f"Write a concise git commit message for this "
                                f"diff:\n{sys.stdin.read()}"))
def cmd_regex(a): print(claude(f"Give a regex for: {a.desc}. Output only the "
                               f"regex.").strip())
def cmd_shell(a): print(claude(f"Give the shell command for: {a.desc}. Output "
                               f"only the command.").strip())

def main():
    p = argparse.ArgumentParser(prog="claude-cli")
    sub = p.add_subparsers(required=True)
    e = sub.add_parser("explain"); e.add_argument("file"); e.set_defaults(f=cmd_explain)
    c = sub.add_parser("commitmsg"); c.set_defaults(f=cmd_commit)
    r = sub.add_parser("regex"); r.add_argument("desc"); r.set_defaults(f=cmd_regex)
    s = sub.add_parser("shell"); s.add_argument("desc"); s.set_defaults(f=cmd_shell)
    args = p.parse_args(); args.f(args)

if __name__ == "__main__":
    main()
