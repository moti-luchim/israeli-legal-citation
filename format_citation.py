#!/usr/bin/env python3
"""Build and check Israeli legal citations according to the Uniform Citation Rules
(כללי האזכור האחיד).

The tool does two things:

1. build  - turn structured details (procedure, number, year, parties, date) into a
            citation string with the correct Hebrew punctuation.
2. check  - scan a citation string and report structural problems.

Nothing here decides whether an authority exists or is still good law. That is what
Nevo, the Judicial Authority site and the Knesset records are for.
"""

import argparse
import re
import sys

GERSHAYIM = "\u05f4"   # ״
GERESH = "\u05f3"      # ׳
NOLE = "\u05e0" + GERESH  # נ׳

CASE_PREFIX = {
    "criminal": "ע" + GERSHAYIM + "פ",   # ע״פ
    "civil": "ע" + GERSHAYIM + "א",      # ע״א
    "leave": "רע" + GERSHAYIM + "א",     # רע״א
    "hcj": "בג" + GERSHAYIM + "ץ",       # בג״ץ
}

DATE_RE = re.compile(r"^\d{1,2}\.\d{1,2}\.\d{4}$")


def build_case(kind, number, year, party_a, party_b, published=None):
    """Return a case citation such as: ע״א 1234/20 פלוני נ׳ אלמוני (פורסם בנבו, 15.3.2021)."""
    if kind not in CASE_PREFIX:
        raise ValueError("unknown procedure: %s (use one of %s)" % (kind, ", ".join(sorted(CASE_PREFIX))))
    number = str(number).strip()
    year = str(year).strip()
    if not re.fullmatch(r"\d{1,5}", number):
        raise ValueError("case number must be digits only")
    if not re.fullmatch(r"\d{2}", year):
        raise ValueError("case year must be two digits, for example 20 for 2020")
    party_a, party_b = party_a.strip(), party_b.strip()
    if not party_a or not party_b:
        raise ValueError("both parties are required")
    out = "%s %s/%s %s %s %s" % (CASE_PREFIX[kind], number, year, party_a, NOLE, party_b)
    if published:
        published = published.strip()
        if not DATE_RE.match(published):
            raise ValueError("publication date must look like 15.3.2021")
        out += " (פורסם בנבו, %s)" % published
    return out + "."


def build_statute(section, law, hebrew_year, year):
    """Return a statute citation such as: סעיף 14 לחוק החוזים (חלק כללי), התשל״ג-1973."""
    section, law = str(section).strip(), law.strip()
    hebrew_year, year = hebrew_year.strip(), str(year).strip()
    if not section or not law:
        raise ValueError("section and law name are required")
    if GERSHAYIM not in hebrew_year:
        raise ValueError("the Hebrew year needs gershayim, for example התשל״ג")
    if not re.fullmatch(r"\d{4}", year):
        raise ValueError("the Gregorian year must have four digits")
    return "סעיף %s ל%s, %s-%s." % (section, law, hebrew_year, year)


def build_regulation(number, name, hebrew_year, year):
    """Return a regulation citation such as: תקנה 3 לתקנות סדר הדין האזרחי, התשמ״ד-1984."""
    number, name = str(number).strip(), name.strip()
    hebrew_year, year = hebrew_year.strip(), str(year).strip()
    if not number or not name:
        raise ValueError("regulation number and name are required")
    if GERSHAYIM not in hebrew_year:
        raise ValueError("the Hebrew year needs gershayim, for example התשמ״ד")
    if not re.fullmatch(r"\d{4}", year):
        raise ValueError("the Gregorian year must have four digits")
    return "תקנה %s ל%s, %s-%s." % (number, name, hebrew_year, year)


def check(citation):
    """Return a list of findings: (severity, message). Severity is 'error' or 'warning'."""
    text = citation.strip()
    findings = []

    if not text:
        return [("error", "empty citation")]

    if '"' in text:
        findings.append(("error", 'straight double quote found - use gershayim (״)'))
    if "'" in text:
        findings.append(("error", "straight apostrophe found - use geresh (׳)"))

    norm = text.replace('"', GERSHAYIM).replace("'", GERESH)
    is_case = any(prefix in norm for prefix in CASE_PREFIX.values())
    if is_case:
        if NOLE not in norm:
            findings.append(("error", "case citations separate the parties with נ׳"))
        m = re.search(r"(\d{1,5})/(\d+)", norm)
        if not m:
            findings.append(("error", "no case number in the form 1234/20"))
        elif len(m.group(2)) != 2:
            findings.append(("warning", "the case year should be two digits"))
        if "פורסם בנבו" in norm:
            m2 = re.search(r"פורסם בנבו,\s*([^)]*)\)", norm)
            if not m2:
                findings.append(("error", "publication note has no date"))
            elif not DATE_RE.match(m2.group(1).strip()):
                findings.append(("error", "publication date must look like 15.3.2021"))
    else:
        if "סעיף" in norm or "תקנה" in norm:
            if not re.search(r"ה[א-ת]+" + GERSHAYIM + r"[א-ת]?-\d{4}", norm):
                findings.append(("error", "statute or regulation needs a Hebrew year and a Gregorian year, e.g. התשל״ג-1973"))
            if "," not in norm:
                findings.append(("error", "a comma separates the law name from the years"))

    if not text.endswith("."):
        findings.append(("warning", "citations close with a full stop"))

    if "דורש אימות" not in text and is_case and "פורסם" not in text:
        findings.append(("warning", "no publication note - verify the authority before relying on it"))

    return findings


def selftest():
    assert build_case("civil", 1234, 20, "פלוני", "אלמוני", "15.3.2021") == \
        "ע״א 1234/20 פלוני נ׳ אלמוני (פורסם בנבו, 15.3.2021)."
    assert build_case("criminal", 5678, 18, "מדינת ישראל", "כהן") == \
        "ע״פ 5678/18 מדינת ישראל נ׳ כהן."
    assert build_statute(14, "חוק החוזים (חלק כללי)", "התשל״ג", 1973) == \
        "סעיף 14 לחוק החוזים (חלק כללי), התשל״ג-1973."
    assert build_regulation(3, "תקנות סדר הדין האזרחי", "התשמ״ד", 1984) == \
        "תקנה 3 לתקנות סדר הדין האזרחי, התשמ״ד-1984."
    assert [s for s, _ in check(build_case("hcj", 9876, 21, "פלוני", "הכנסת"))] == ["warning"]
    bad = 'ע"א 1234/2020 פלוני נ\' אלמוני'
    messages = [m for _, m in check(bad)]
    assert any("gershayim" in m for m in messages), messages
    assert any("two digits" in m for m in messages), messages
    assert any("full stop" in m for m in messages), messages
    try:
        build_case("civil", 12, 2020, "א", "ב")
    except ValueError:
        pass
    else:
        raise AssertionError("a four digit case year must be refused")
    return "selftest passed"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Build and check Israeli legal citations")
    sub = parser.add_subparsers(dest="command", required=True)

    p_case = sub.add_parser("case", help="build a case citation")
    p_case.add_argument("--kind", required=True, choices=sorted(CASE_PREFIX))
    p_case.add_argument("--number", required=True)
    p_case.add_argument("--year", required=True)
    p_case.add_argument("--a", required=True, help="first party")
    p_case.add_argument("--b", required=True, help="second party")
    p_case.add_argument("--published", help="publication date, e.g. 15.3.2021")

    p_stat = sub.add_parser("statute", help="build a statute citation")
    p_stat.add_argument("--section", required=True)
    p_stat.add_argument("--law", required=True)
    p_stat.add_argument("--hebrew-year", required=True)
    p_stat.add_argument("--year", required=True)

    p_reg = sub.add_parser("regulation", help="build a regulation citation")
    p_reg.add_argument("--number", required=True)
    p_reg.add_argument("--name", required=True)
    p_reg.add_argument("--hebrew-year", required=True)
    p_reg.add_argument("--year", required=True)

    p_check = sub.add_parser("check", help="check an existing citation")
    p_check.add_argument("citation")

    sub.add_parser("selftest", help="run the built-in tests")

    args = parser.parse_args(argv)
    try:
        if args.command == "case":
            print(build_case(args.kind, args.number, args.year, args.a, args.b, args.published))
        elif args.command == "statute":
            print(build_statute(args.section, args.law, args.hebrew_year, args.year))
        elif args.command == "regulation":
            print(build_regulation(args.number, args.name, args.hebrew_year, args.year))
        elif args.command == "check":
            findings = check(args.citation)
            if not findings:
                print("ok: no structural problems found")
            for severity, message in findings:
                print("%s: %s" % (severity, message))
            if any(s == "error" for s, _ in findings):
                return 1
        elif args.command == "selftest":
            print(selftest())
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
