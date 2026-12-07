"""مولّد تلقائياً — مكتبة langgraph_swarm لـ APL.

مكتبة langgraph_swarm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langgraph_swarm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGGRAPH_SWARM_FUNCS = {
    "لانجراف_سوارم_سوارم_أضف_اكتيف_اجينت_راوتير": "langgraph_swarm.swarm.add_active_agent_router",
    "لانجراف_سوارم_سوارم_إنشاء_سوارم": "langgraph_swarm.swarm.create_swarm",
    "لانجراف_سوارم_سوارم_سوارم_حالة": "langgraph_swarm.swarm.SwarmState",
    "لانجراف_سوارم_هاندوف_إنشاء_هاندوف_تول": "langgraph_swarm.handoff.create_handoff_tool",
    "لانجراف_سوارم_هاندوف_جلب_هاندوف_ديستيناتيونس": "langgraph_swarm.handoff.get_handoff_destinations",
}

LANGGRAPH_SWARM_CONSTS = {
    "لانجراف_سوارم_سوارم_START": "langgraph_swarm.swarm.START",
    "لانجراف_سوارم_هاندوف_ميتاداتا_KEY_هاندوف_ديستيناتيون": "langgraph_swarm.handoff.METADATA_KEY_HANDOFF_DESTINATION",
}

IMPORT_MODULES = ['langgraph_swarm', 'langgraph_swarm.handoff', 'langgraph_swarm.swarm']
IMPORT_CHECK = r"(?<![\w.])(?:langgraph_swarm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGGRAPH_SWARM_HELP = [
    "# langgraph_swarm - مكتبة langgraph_swarm للغة APL",
]

_LANGGRAPH_SWARM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langgraph_swarm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGGRAPH_SWARM_CONSTS:
        return LANGGRAPH_SWARM_CONSTS[word]
    if word in LANGGRAPH_SWARM_FUNCS:
        return LANGGRAPH_SWARM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGGRAPH_SWARM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGGRAPH_SWARM_TOKEN.sub(_langgraph_swarm_replace, text)
