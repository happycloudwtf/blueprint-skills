#!/usr/bin/env python3
"""Conservative, read-only comparison of two explicitly supplied OpenAPI JSON contracts."""
import argparse
import json
from pathlib import Path
import sys

METHODS=set("get put post delete options head patch trace".split())
MAX_BYTES=8_000_000
def pairs(items):
    result={}
    for k,v in items:
        if k in result: raise ValueError("duplicate key")
        result[k]=v
    return result
def load(path):
    if not path.is_file() or path.stat().st_size>MAX_BYTES: raise ValueError("invalid input")
    with path.open(encoding="utf-8-sig") as file:
        d=json.load(file,object_pairs_hook=pairs)
    if not isinstance(d,dict) or not str(d.get("openapi","")).startswith(("3.0.","3.1.")) or not isinstance(d.get("paths"),dict):
        raise ValueError("OpenAPI 3 JSON expected")
    return d

def run(old,new):
    fail=[]
    review=[]
    checked=0
    budget=20000
    seen=set()
    def notice(out,at,kind):
        if len(out)<500 and {"location":at,"change":kind} not in out:
            out.append({"location":at,"change":kind})
    def bad(at,kind): notice(fail,at,kind)
    def manual(at,kind): notice(review,at,kind)
    def resolve(x,doc,at):
        visited=set()
        while isinstance(x,dict) and "$ref" in x:
            r=x["$ref"]
            if not isinstance(r,str) or not r.startswith("#/") or r in visited:
                manual(at,"external_or_recursive_reference"); return None
            if len(x)>1:
                manual(at,"reference_with_siblings")
            visited.add(r)
            try:
                x=doc
                for segment in r[2:].split("/"):
                    x=x[segment.replace("~1","/").replace("~0","~")]
            except (TypeError,KeyError,IndexError):
                manual(at,"unresolved_reference"); return None
        return x
    def schema(a,b,at,direction):
        nonlocal budget
        budget-=1
        if budget<0: manual(at,"comparison_budget_exceeded");return
        a,b=resolve(a,old,at),resolve(b,new,at)
        if a is None or b is None:
            if a!=b: manual(at,"missing_or_unresolved_schema")
            return
        if not isinstance(a,dict) or not isinstance(b,dict):
            if a!=b: manual(at,"boolean_or_complex_schema")
            return
        key=(id(a),id(b),direction)
        if key in seen: return
        seen.add(key)
        if a.get("type")!=b.get("type"):
            manual(at,"schema_type_changed")
        ae,be=a.get("enum"),b.get("enum")
        if ae!=be:
            if isinstance(ae,list) and isinstance(be,list):
                if direction=="request" and any(v not in be for v in ae): bad(at,"request_enum_narrowed")
                elif direction=="response" and any(v not in ae for v in be): bad(at,"response_enum_expanded")
            else: manual(at,"enum_constraint_changed")
        ap,bp=a.get("properties",{}),b.get("properties",{})
        ar,br=set(a.get("required",[])),set(b.get("required",[]))
        if direction=="request":
            for k in sorted(br-ar): bad(at+"/"+k,"request_property_newly_required")
            for k in sorted(ap.keys()-bp.keys()): manual(at+"/"+k,"request_property_removed")
        else:
            for k in sorted(ap.keys()-bp.keys()):
                bad(at+"/"+k,"response_property_removed")
            for k in sorted(ar-br): bad(at+"/"+k,"response_property_no_longer_required")
        for k in sorted(ap.keys() & bp.keys()): schema(ap[k],bp[k],at+"/"+k,direction)
        if "items" in a or "items" in b:
            schema(a.get("items"),b.get("items"),at+"/items",direction)
        ignored={"type","enum","properties","required","items","description","title","example","examples","deprecated","externalDocs"}
        for k in sorted((a.keys()|b.keys())-ignored):
            if a.get(k)!=b.get(k) or k in {"oneOf","anyOf","allOf","not","if","then","else","additionalProperties","patternProperties","unevaluatedProperties","contains"} and k in a:
                manual(at,"complex_or_changed_schema_keyword:"+k)
    def params(pathitem,operation,doc,at):
        result={}
        for p in pathitem.get("parameters",[])+operation.get("parameters",[]):
            p=resolve(p,doc,at)
            if p is None: continue
            result[(p["in"],p["name"])]=p
        return result
    def content(a,b,at,direction):
        ac,bc=a.get("content",{}),b.get("content",{})
        for media in sorted(ac.keys()-bc.keys()): bad(at+"/"+media,direction+"_media_type_removed")
        if direction=="response" and bc.keys()-ac.keys(): manual(at,"additional_response_media_types")
        for media in sorted(ac.keys()&bc.keys()):
            x,y=ac[media],bc[media]
            schema(x.get("schema"),y.get("schema"),at+"/"+media,direction)
            if any(x.get(k)!=y.get(k) for k in (x.keys()|y.keys())-{"schema","example","examples"}):
                manual(at+"/"+media,"media_encoding_or_metadata_changed")
    if old.get("security")!=new.get("security"):
        manual("security","global_security_changed")
    if old.get("servers")!=new.get("servers"):
        manual("servers","global_servers_changed")
    for route,raw_pi in old["paths"].items():
        pi=resolve(raw_pi,old,route)
        pj=resolve(new["paths"].get(route,{}),new,route)
        if pi is None or pj is None: continue
        if any(pi.get(k)!=pj.get(k) for k in (pi.keys()|pj.keys())-METHODS-{"parameters","summary","description"}):
            manual(route,"path_item_metadata_changed")
        for method in sorted(pi.keys()&METHODS):
            at=method.upper()+" "+route
            if method not in pj: bad(at,"operation_removed");continue
            checked+=1
            a,b=pi[method],pj[method]
            pa,pb=params(pi,a,old,at),params(pj,b,new,at)
            for k in sorted(pa.keys()-pb.keys()):
                manual(at+"/parameter/"+"/".join(k),"parameter_removed")
            for k in sorted(pb):
                if pb[k].get("required",False) and (k not in pa or not pa[k].get("required",False)):
                    bad(at+"/parameter/"+"/".join(k),"new_required_parameter")
            for k in sorted(pa.keys()&pb.keys()):
                x,y=pa[k],pb[k]
                loc=at+"/parameter/"+"/".join(k)
                schema(x.get("schema"),y.get("schema"),loc,"request")
                if any(x.get(t)!=y.get(t) for t in (x.keys()|y.keys())-{"schema","required","description","example","examples","deprecated"}):
                    manual(loc,"parameter_serialization_or_metadata_changed")
            ra=resolve(a.get("requestBody"),old,at);rb=resolve(b.get("requestBody"),new,at)
            if rb and rb.get("required") and not (ra and ra.get("required")):
                bad(at,"new_required_request_body")
            if ra and not rb: bad(at,"request_body_removed")
            if ra and rb: content(ra,rb,at+"/requestBody","request")
            if not ra and rb and not rb.get("required"): manual(at,"optional_request_body_added")
            aa,bb=a.get("responses",{}),b.get("responses",{})
            for code in sorted(aa.keys()-bb.keys()): bad(at+"/response/"+code,"response_status_removed")
            if bb.keys()-aa.keys(): manual(at,"response_status_added")
            for code in sorted(aa.keys()&bb.keys()):
                loc=at+"/response/"+code
                x,y=resolve(aa[code],old,loc),resolve(bb[code],new,loc)
                if x is None or y is None: continue
                content(x,y,loc,"response")
                if any(x.get(k)!=y.get(k) for k in (x.keys()|y.keys())-{"description","content"}): manual(loc,"response_headers_links_or_metadata_changed")
            if any(a.get(k)!=b.get(k) for k in (a.keys()|b.keys())-{"parameters","requestBody","responses","summary","description","tags","deprecated","externalDocs"}):
                manual(at,"operation_metadata_security_or_callbacks_changed")
    for k in ("securitySchemes","callbacks","links","pathItems"):
        if old.get("components",{}).get(k)!=new.get("components",{}).get(k): manual("components/"+k,"complex_component_changed")
    for k in (old.keys()|new.keys())-{"openapi","info","paths","components","security","servers","tags","externalDocs"}:
        if old.get(k)!=new.get(k): manual(k,"unsupported_root_field_changed")
    if old["openapi"]!=new["openapi"]: manual("openapi","specification_version_changed")
    return {"status":"FAIL" if fail else "BLOCKED" if review else "PASS","breaking":fail,"manual_review":review,
            "operations_compared":checked,"limitations":["Supported subset only; not a full compatibility or schema-validity proof.",
            "Local JSON pointers only; no external retrieval. Complex schema constraints, auth and serialization require independent review.",
            "Response additions may affect strict clients; new operations and unused components are not fully assessed."]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--old",type=Path,required=True)
    p.add_argument("--new",type=Path,required=True)
    a=p.parse_args()
    try: result=run(load(a.old),load(a.new))
    except (OSError,ValueError,TypeError,KeyError,AttributeError,RecursionError):
        result={"status":"BLOCKED","reason":"invalid, unsupported, oversized or malformed OpenAPI JSON input"}
    print(json.dumps(result,ensure_ascii=True,indent=2))
    return {"PASS":0,"FAIL":1,"BLOCKED":2}[result["status"]]
if __name__=="__main__":
    sys.exit(main())
