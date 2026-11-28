"""How the Azerbaijani voice should say English technical terms.

Write a term in a segment's `say` text as {key}, e.g. "{pytest} testi" or "{float}ları".
Each value is an Azerbaijani-letter spelling that makes an az-AZ voice read the term the English way.
Fix a respelling here once and every lesson picks it up. Azerbaijani "c" is the English "j" sound and "ç" is "ch". Symbols (underscore, dash, equals) stay in
Azerbaijani: "alt xətt", "tire", "bərabərdir".
"""
import re

TERMS = {
    # languages, tools, libraries
    "Python": "Paytan",
    "pytest": "Paytest",
    "Playwright": "Pleyrayt",
    "requests": "rikvests",
    "conftest": "konftest",
    "venv": "vi env",
    "pip": "pip",
    "JSON": "Ceysən",
    "API": "ey pi ay",
    "SDET": "Es-Di-İ-Ti",
    "SDETs": "Es-Di-İ-Tiz",
    "GitHub": "Githab",
    "CI": "si ay",
    "TestMarket Lab": "Test Market Ləb",
    # pytest words
    "assert": "əsört",
    "assertion failed": "əsörşın feyld",
    "PASSED": "pəst",
    "FAILED": "feyld",
    "raises": "reyziz",
    "approx": "əproks",
    "as": "əz",
    "exc_info": "eks info",
    "fixture": "fiksçər",
    "parametrize": "pərəmətrayz",
    "float": "flout",
    "debug": "dibaq",
    "params": "pərəmz",
    "category": "ketəqori",
    "electronics": "ilektroniks",
    "product": "prodəkt",
    "status code": "steytəs koud",
    # names from Python for SDETs, Modul 1 code
    "test_this_runs": "test dis rans",
    "helper_not_a_test": "helpər nat ə test",
    "TestProducts": "test prodəkts",
    # command-line flags (English letter names)
    "-v": "tire vi",
    "-q": "tire kyu",
    "-x": "tire eks",
    "-k": "tire key",
}

def expand(text, extra=None):
    """Replace each {term} with its respelling. `extra` = a lesson's own terms.py, checked first."""
    table = {**TERMS, **(extra or {})}
    def sub(m):
        key = m.group(1)
        if key not in table:
            raise KeyError(f"No respelling for {{{key}}}: add it to pronunciation.py")
        return table[key]
    return re.sub(r"\{([^{}]+)\}", sub, text)
