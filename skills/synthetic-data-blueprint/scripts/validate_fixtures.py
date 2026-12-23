#!/usr/bin/env python3
"""Read-only validator for explicit synthetic JSON fixture contracts."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

TYPES = {"string", "integer", "number", "boolean"}
LIMIT = 16 * 1024 * 1024


class ContractError(ValueError):
    pass


def strict_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ContractError("duplicate JSON object key")
        result[key] = value
    return result


def finite_number(value):
    return type(value) is int or (type(value) is float and math.isfinite(value))


def valid_type(value, kind):
    return {
        "string": lambda: type(value) is str,
        "integer": lambda: type(value) is int,
        "number": lambda: finite_number(value),
        "boolean": lambda: type(value) is bool,
    }[kind]()


def scalar_key(value):
    # JSON booleans are not numbers. Integers and floats share numeric equality.
    if value is None:
        return ("null", None)
    if type(value) is bool:
        return ("boolean", value)
    if type(value) is str:
        return ("string", value)
    if finite_number(value):
        return ("number", value)
    raise ContractError("unsupported non-scalar key")


def names(value, available, where, *, allow_empty=False):
    if not isinstance(value, list) or (not value and not allow_empty):
        raise ContractError(f"{where} must be a non-empty field-name array")
    if any(not isinstance(x, str) or x not in available for x in value):
        raise ContractError(f"{where} refers to an undeclared field")
    if len(set(value)) != len(value):
        raise ContractError(f"{where} repeats a field")
    return tuple(value)


def mapping(value, where):
    if not isinstance(value, dict):
        raise ContractError(f"{where} must be an object")
    return value


def allowed(obj, keys, where):
    if set(obj) - keys:
        raise ContractError(f"{where} contains unsupported keys")


def prepare(data):
    data = mapping(data, "document")
    allowed(data, {"tables"}, "document")
    raw = mapping(data.get("tables"), "tables")
    if not raw:
        raise ContractError("at least one declared table is required")
    tables = {}
    for table, entry in raw.items():
        if not table:
            raise ContractError("empty table name")
        entry = mapping(entry, "table entry")
        allowed(entry, {"schema", "records"}, "table entry")
        spec = mapping(entry.get("schema"), "schema")
        allowed(spec, {"fields", "primary_key", "unique", "required", "foreign_keys", "allow_extra"}, "schema")
        fields = mapping(spec.get("fields"), "fields")
        if not fields or any(not f for f in fields):
            raise ContractError("fields must declare nonempty names")
        for field, rule in fields.items():
            rule = mapping(rule, "field rule")
            allowed(rule, {"type", "nullable", "enum", "minimum", "maximum", "min_length", "max_length"}, "field rule")
            kind = rule.get("type")
            if not isinstance(kind, str) or kind not in TYPES:
                raise ContractError("unsupported field type")
            if type(rule.get("nullable", False)) is not bool:
                raise ContractError("nullable must be boolean")
            if "enum" in rule:
                choices = rule["enum"]
                if not isinstance(choices, list) or not choices or any(not valid_type(v, kind) for v in choices):
                    raise ContractError("enum must contain values of its declared scalar type")
                if len({scalar_key(v) for v in choices}) != len(choices):
                    raise ContractError("enum contains duplicate values")
            for k in ("minimum", "maximum"):
                if k in rule and (kind not in {"integer","number"} or not finite_number(rule[k])):
                    raise ContractError("numeric bounds require finite numeric field values")
            if "minimum" in rule and "maximum" in rule and rule["minimum"] > rule["maximum"]:
                raise ContractError("minimum exceeds maximum")
            for k in ("min_length", "max_length"):
                if k in rule and (kind != "string" or type(rule[k]) is not int or rule[k] < 0):
                    raise ContractError("string length bounds require nonnegative integers")
            if "min_length" in rule and "max_length" in rule and rule["min_length"] > rule["max_length"]:
                raise ContractError("min_length exceeds max_length")
        pk = names(spec.get("primary_key", []), fields, "primary_key", allow_empty=True)
        req = set(names(spec.get("required", []), fields, "required", allow_empty=True)) | set(pk)
        uniques = spec.get("unique", [])
        if not isinstance(uniques, list):
            raise ContractError("unique must be an array of key arrays")
        uniques = [names(x, fields, "unique key") for x in uniques]
        if len(set(uniques)) != len(uniques):
            raise ContractError("duplicate unique constraint")
        extra = spec.get("allow_extra", False)
        if type(extra) is not bool:
            raise ContractError("allow_extra must be boolean")
        fk = spec.get("foreign_keys", [])
        if not isinstance(fk, list):
            raise ContractError("foreign_keys must be an array")
        rows = entry.get("records")
        if not isinstance(rows, list):
            raise ContractError("records must be an array")
        tables[table] = (fields, pk, req, uniques, extra, fk, rows)
    refs = {}
    for table,(fields,pk,req,uniques,extra,fk,rows) in tables.items():
        refs[table] = []
        for f in fk:
            f = mapping(f, "foreign key")
            allowed(f, {"fields","table","references","allow_null"}, "foreign key")
            local = names(f.get("fields"), fields, "foreign key fields")
            target = f.get("table")
            if not isinstance(target, str) or target not in tables:
                raise ContractError("foreign key target table is undeclared")
            target_fields, target_pk, _, target_uniques, *_ = tables[target]
            remote = names(f.get("references"), target_fields, "foreign key references")
            if len(local) != len(remote) or remote not in [target_pk, *target_uniques]:
                raise ContractError("foreign key must reference a declared primary/unique key in its exact ordered columns")
            if any(fields[l]["type"] != target_fields[r]["type"] for l,r in zip(local,remote)):
                raise ContractError("foreign key field types do not match referenced field types")
            nullable = f.get("allow_null", False)
            if type(nullable) is not bool:
                raise ContractError("foreign key allow_null must be boolean")
            refs[table].append((local,target,remote,nullable))
    return tables, refs


def validate(data):
    tables, refs = prepare(data)
    issues = []
    count = 0

    def issue(code, table, row, fields=()):
        nonlocal count
        count += 1
        if len(issues) < 200:
            issues.append({"code":code,"table":table,"row":row,"fields":list(fields)})

    def usable(row, columns, fields):
        return isinstance(row, dict) and all(f in row and row[f] is not None and valid_type(row[f], fields[f]["type"]) for f in columns)

    def key(row, columns):
        return tuple(scalar_key(row[f]) for f in columns)

    indexes = {}
    for table, (fields,pk,required,unique,extra,fk,rows) in tables.items():
        for i,row in enumerate(rows):
            if not isinstance(row, dict):
                issue("row_not_object",table,i)
                continue
            if not extra and set(row)-set(fields):
                issue("unknown_fields",table,i)
            for f in sorted(required-set(row)):
                issue("missing_required",table,i,(f,))
            for f,rule in fields.items():
                if f not in row:
                    continue
                value = row[f]
                if value is None:
                    if f in pk or not rule.get("nullable", False):
                        issue("null_not_allowed",table,i,(f,))
                    continue
                if not valid_type(value,rule["type"]):
                    issue("wrong_type",table,i,(f,))
                    continue
                if "enum" in rule and scalar_key(value) not in {scalar_key(v) for v in rule["enum"]}:
                    issue("invalid_enum",table,i,(f,))
                if "minimum" in rule and value < rule["minimum"] or "maximum" in rule and value > rule["maximum"]:
                    issue("out_of_bounds",table,i,(f,))
                if "min_length" in rule and len(value)<rule["min_length"] or "max_length" in rule and len(value)>rule["max_length"]:
                    issue("invalid_length",table,i,(f,))
        for cols in dict.fromkeys(([pk] if pk else [])+unique):
            seen = set()
            for i,row in enumerate(rows):
                if not usable(row,cols,fields):
                    continue
                k=key(row,cols)
                if k in seen:
                    issue("duplicate_key",table,i,cols)
                seen.add(k)
            indexes[table,cols]=seen

    for table, (fields,pk,required,unique,extra,fk,rows) in tables.items():
        for local,target,remote,nullable in refs[table]:
            for i,row in enumerate(rows):
                if not isinstance(row,dict):
                    continue
                if any(f not in row for f in local):
                    issue("missing_foreign_key_field",table,i,local)
                elif all(row[f] is None for f in local):
                    if not nullable:
                        issue("null_foreign_key",table,i,local)
                elif any(row[f] is None for f in local):
                    issue("partial_null_foreign_key",table,i,local)
                elif usable(row,local,fields) and key(row,local) not in indexes[target,remote]:
                    issue("missing_foreign_key_target",table,i,local)
    return {"status":"FAIL" if count else "PASS","table_count":len(tables),"row_count":sum(len(t[-1]) for t in tables.values()),"issue_count":count,"issues":issues,"issues_truncated":count>len(issues)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True, help="explicit local JSON contract and fixtures")
    args = parser.parse_args()
    try:
        # Never output actual fixture values or parser snippets.
        with args.input.open("rb") as f:
            raw=f.read(LIMIT+1)
        if len(raw)>LIMIT:
            raise ContractError("input exceeds 16 MiB")
        data=json.loads(raw.decode("utf-8-sig"), object_pairs_hook=strict_object, parse_constant=lambda _: (_ for _ in ()).throw(ContractError("nonfinite JSON value")))
        result=validate(data)
    except ContractError as e:
        result={"status":"BLOCKED","issues":[{"code":"invalid_contract","detail":str(e)}]}
    except (OSError, UnicodeError, json.JSONDecodeError, RecursionError, ValueError):
        result={"status":"BLOCKED","issues":[{"code":"unreadable_or_invalid_json"}]}
    print(json.dumps(result,ensure_ascii=True,sort_keys=True))
    return {"PASS":0,"FAIL":1,"BLOCKED":2}[result["status"]]


if __name__=="__main__":
    sys.exit(main())
