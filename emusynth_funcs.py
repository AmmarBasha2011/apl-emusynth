"""مولّد تلقائياً — مكتبة emusynth لـ APL.

مكتبة emusynth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية emusynth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EMUSYNTH_FUNCS = {
    "مكتبة_تدفق_تسلسل_اوتوديتيكت_بورت": "emusynth.stream_seq.autodetect_port",
    "مكتبة_تدفق_تسلسل_تزامن_اوتوديتيكت_بورت": "emusynth.stream_seq_sync.autodetect_port",
    "مكتبة_تدفق_تسلسل_تزامن_حمّل_تسلسل": "emusynth.stream_seq_sync.load_sequence",
    "مكتبة_تدفق_تسلسل_تزامن_مين": "emusynth.stream_seq_sync.main",
    "مكتبة_تدفق_تسلسل_حمّل_تسلسل": "emusynth.stream_seq.load_sequence",
    "مكتبة_تدفق_تسلسل_ريدلين_ونتيل": "emusynth.stream_seq.readline_until",
    "مكتبة_تدفق_تسلسل_مين": "emusynth.stream_seq.main",
}

EMUSYNTH_CONSTS = {
    "مكتبة_تدفق_تسلسل_CHUNK": "emusynth.stream_seq.CHUNK",
    "مكتبة_تدفق_تسلسل_SEND_هيدروم": "emusynth.stream_seq.SEND_HEADROOM",
    "مكتبة_تدفق_تسلسل_UNO_QUEUE_SIZE": "emusynth.stream_seq.UNO_QUEUE_SIZE",
}

IMPORT_MODULES = ['emusynth', 'emusynth.stream_seq', 'emusynth.stream_seq_sync']
IMPORT_CHECK = r"(?<![\w.])(?:emusynth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EMUSYNTH_HELP = [
    "# emusynth - مكتبة emusynth للغة APL",
]

_EMUSYNTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _emusynth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EMUSYNTH_CONSTS:
        return EMUSYNTH_CONSTS[word]
    if word in EMUSYNTH_FUNCS:
        return EMUSYNTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EMUSYNTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EMUSYNTH_TOKEN.sub(_emusynth_replace, text)
