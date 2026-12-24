"""Structural continuity checks (not literary/canon verification)."""
import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
KINDS = set("KOTRHF")
STATUSES = {"proposed", "accepted", "rejected", "superseded"}
PREFIXES = {"sources": "SRC", "claims": "CLM", "timeline": "EVT",
            "characters": "CHR", "mysteries": "MYS"}

def validate(root=ROOT):
    errors = []
    def err(where, msg):
        errors.append(f"{where}: {msg}")
    def read(name):
        try:
            return json.loads((root / "data" / f"{name}.json").read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            err(name, str(exc))
            return None
    dimensions = read("world-states")
    if not isinstance(dimensions, dict):
        err("world-states", "expected object")
        dimensions = {}
    for key, vals in dimensions.items():
        if not isinstance(vals, list) or not vals or any(not isinstance(v,str) for v in vals) or len(set(vals)) != len(vals):
            err("world-states", f"invalid values for {key}")
    tables = {}
    for name,prefix in PREFIXES.items():
        raw = read(name)
        rows = {}
        if not isinstance(raw,list):
            err(name,"expected list")
            raw=[]
        for item in raw:
            if not isinstance(item,dict):
                err(name,"expected object")
                continue
            key=item.get("id")
            if not isinstance(key,str) or not re.fullmatch(prefix+r"-[A-Z0-9][A-Z0-9-]*",key):
                err(name,f"invalid ID {key!r}")
                continue
            if key in rows:
                err(name,f"duplicate {key}")
            rows[key]=item
        tables[name]=rows
    def required_text(item,field,key):
        if not isinstance(item.get(field),str) or not item[field].strip():
            err(key,f"missing {field}")
    def conditions(item,key):
        c=item.get("conditions",{})
        if not isinstance(c,dict):
            err(key,"conditions must be object")
            return {}
        for dim,val in c.items():
            allowed=dimensions.get(dim)
            if not isinstance(allowed,list) or val not in allowed:
                err(key,f"invalid condition {dim}={val}")
        return c
    def implies(a,b):
        return all(a.get(k)==v for k,v in b.items())
    def overlap(a,b):
        return all(k not in b or b[k]==v for k,v in a.items())
    def active(x):
        return x.get("status") in {"proposed","accepted"}
    def refs(item,field,target,key,mandatory=False):
        vals=item.get(field,[])
        if not isinstance(vals,list) or any(not isinstance(x,str) for x in vals):
            err(key,f"{field} must be a list of IDs")
            return []
        if mandatory and not vals:
            err(key,f"{field} cannot be empty")
        if len(set(vals)) != len(vals):
            err(key,f"duplicate {field}")
        for v in vals:
            if v not in tables[target]:
                err(key,f"unknown {field}: {v}")
            elif item.get("status")=="accepted" and tables[target][v].get("status") in {"proposed","rejected","superseded"}:
                err(key,f"accepted record references unaccepted {v}")
        return [v for v in vals if v in tables[target]]
    for key,s in tables["sources"].items():
        for f in ("title","url","accessed","access_mode"):
            required_text(s,f,key)
        if s.get("kind") not in KINDS-{"F","H"}:
            err(key,"source kind must be K/O/T/R")
        url=urlparse(str(s.get("url","")))
        if url.scheme not in {"https","http"} or not url.netloc:
            err(key,"invalid source URL")
        try:
            date.fromisoformat(str(s.get("accessed","")))
        except ValueError:
            err(key,"accessed must be ISO date")
    for name in ("claims","timeline","characters","mysteries"):
        for key,item in tables[name].items():
            if item.get("status") not in STATUSES:
                err(key,"invalid status")
            conditions(item,key)
    for key,c in tables["claims"].items():
        required_text(c,"statement",key)
        if c.get("kind") not in KINDS:
            err(key,"invalid evidence kind")
        src=refs(c,"source_ids","sources",key,c.get("kind") in {"K","O","T","R"})
        if c.get("kind") in {"K","O","T","R"} and not any(tables["sources"][s].get("kind")==c.get("kind") for s in src):
            err(key,"claim needs a source of matching evidence kind")
        if c.get("kind") != "K":
            required_text(c,"uncertainty",key)
    events=tables["timeline"]
    graph={}
    def year(value,key,field):
        if value is not None and (type(value) is not int or value < 0):
            err(key,f"invalid {field}")
            return None
        return value
    def interval(item,key):
        a,b=year(item.get("start_year"),key,"start_year"),year(item.get("end_year"),key,"end_year")
        if a is not None and b is not None and a>b:
            err(key,"start_year > end_year")
        return a,b
    for key,e in events.items():
        required_text(e,"title",key)
        a,b=interval(e,key)
        claim_ids=refs(e,"claim_ids","claims",key,True)
        deps=refs(e,"depends_on","timeline",key)
        if not active(e):
            continue
        graph[key]=[]
        for cid in claim_ids:
            if not implies(conditions(e,key),conditions(tables["claims"][cid],cid)):
                err(key,f"conditions do not imply claim {cid}")
        for dep in deps:
            other=events[dep]
            if not active(other):
                err(key,f"dependency inactive: {dep}")
                continue
            graph[key].append(dep)
            if not implies(conditions(e,key),conditions(other,dep)):
                err(key,f"conditions do not imply dependency {dep}")
            _,end=interval(other,dep)
            if a is not None and end is not None and a<end:
                err(key,f"starts before dependency {dep} ends")
    seen=set()
    stack=set()
    def visit(node):
        if node in stack:
            err(node,"dependency cycle")
            return
        if node in seen: return
        stack.add(node)
        for nxt in graph.get(node,[]): visit(nxt)
        stack.remove(node)
        seen.add(node)
    for node in graph: visit(node)
    for key,ch in tables["characters"].items():
        required_text(ch,"name",key)
        states=ch.get("states",[])
        if not isinstance(states,list):
            err(key,"states must be list")
            continue
        valid=[]
        for state in states:
            if not isinstance(state,dict):
                err(key,"state must be object")
                continue
            y=year(state.get("year"),key,"state year")
            life=state.get("life")
            if life not in {"alive","dead","unknown"}:
                err(key,"invalid life state")
            if life!="unknown" and y is None:
                err(key,"known life state requires year")
            refs(state,"claim_ids","claims",key,True)
            c=conditions(state,key)
            if not implies(c,conditions(ch,key)):
                err(key,"state conditions must imply character conditions")
            if y is not None: valid.append((y,life,c))
        if not active(ch): continue
        for a,life,ac in valid:
            for b,other,bc in valid:
                if life=="dead" and other=="alive" and b>=a and overlap(ac,bc):
                    err(key,f"alive at {b} after death at {a} in overlapping world state")
    for key,m in tables["mysteries"].items():
        required_text(m,"title",key)
        refs(m,"setup_claim_ids","claims",key,True)
        refs(m,"clue_claim_ids","claims",key)
        p=m.get("payoff_event_id")
        if p is not None:
            refs({**m,"payoff":[p]},"payoff","timeline",key)
        # An open accepted mystery is permitted; a promised final payoff is reviewed manually.
    # Check local relative Markdown links in editorial docs; no remote crawl.
    for md in root.rglob("*.md"):
        if ".git" in md.parts: continue
        content=md.read_text(encoding="utf-8")
        for raw in re.findall(r"\[[^\]\n]+\]\(([^\s)]+)\)",content):
            path=urlparse(raw).path
            if not path or urlparse(raw).scheme or raw.startswith("//"): continue
            if not (md.parent/path).exists():
                err(str(md.relative_to(root)),f"missing local link {raw}")
    return sorted(set(errors))

if __name__=="__main__":
    errors=validate()
    if errors:
        print("\n".join(errors))
        raise SystemExit(1)
    print("Continuity structure: PASS (human narrative review still required)")
