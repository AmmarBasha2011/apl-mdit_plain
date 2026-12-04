"""مولّد تلقائياً — مكتبة mdit_plain لـ APL.

مكتبة mdit_plain للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mdit_plain، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MDIT_PLAIN_FUNCS = {
    "مديت_بلين_رينديرير_HTML_نص_رينديرير": "mdit_plain.renderer.HTMLTextRenderer",
    "مديت_بلين_رينديرير_HTML_نص_رينديرير_ريسيت": "mdit_plain.renderer.HTMLTextRenderer.reset",
    "مديت_بلين_رينديرير_HTML_نص_رينديرير_ريندير": "mdit_plain.renderer.HTMLTextRenderer.render",
    "مديت_بلين_رينديرير_HTML_نص_رينديرير_هاندل_بيانات": "mdit_plain.renderer.HTMLTextRenderer.handle_data",
    "مديت_بلين_رينديرير_رينديرير_بلين": "mdit_plain.renderer.RendererPlain",
    "مديت_بلين_رينديرير_رينديرير_بلين_ريندير": "mdit_plain.renderer.RendererPlain.render",
    "مديت_بلين_رينديرير_رينديرير_بلين_ريندير_افتراضي": "mdit_plain.renderer.RendererPlain.render_default",
    "مديت_بلين_رينديرير_رينديرير_بلين_ريندير_باراجراف_أغلق": "mdit_plain.renderer.RendererPlain.render_paragraph_close",
    "مديت_بلين_رينديرير_رينديرير_بلين_ريندير_باراجراف_افتح": "mdit_plain.renderer.RendererPlain.render_paragraph_open",
    "مديت_بلين_رينديرير_رينديرير_بلين_ريندير_بوليت_قائمة_أغلق": "mdit_plain.renderer.RendererPlain.render_bullet_list_close",
    "مديت_بلين_رينديرير_رينديرير_بلين_ريندير_سوفتبريك": "mdit_plain.renderer.RendererPlain.render_softbreak",
    "مديت_بلين_رينديرير_رينديرير_بلين_ريندير_فينك": "mdit_plain.renderer.RendererPlain.render_fence",
    "مديت_بلين_رينديرير_رينديرير_بلين_ريندير_قائمة_عنصر_افتح": "mdit_plain.renderer.RendererPlain.render_list_item_open",
    "مديت_بلين_رينديرير_رينديرير_بلين_ريندير_كود_بلوك": "mdit_plain.renderer.RendererPlain.render_code_block",
    "مديت_بلين_رينديرير_رينديرير_بلين_ريندير_كود_ينلين": "mdit_plain.renderer.RendererPlain.render_code_inline",
    "مديت_بلين_رينديرير_رينديرير_بلين_ريندير_نص": "mdit_plain.renderer.RendererPlain.render_text",
    "مديت_بلين_رينديرير_رينديرير_بلين_ريندير_هاردبريك": "mdit_plain.renderer.RendererPlain.render_hardbreak",
    "مديت_بلين_رينديرير_رينديرير_بلين_ريندير_هتمل_بلوك": "mdit_plain.renderer.RendererPlain.render_html_block",
    "مديت_بلين_رينديرير_رينديرير_بلين_ريندير_هيدينج_أغلق": "mdit_plain.renderer.RendererPlain.render_heading_close",
    "مديت_بلين_رينديرير_رينديرير_بلين_ريندير_هيدينج_افتح": "mdit_plain.renderer.RendererPlain.render_heading_open",
    "مديت_بلين_رينديرير_رينديرير_بلين_ريندير_ورديريد_قائمة_أغلق": "mdit_plain.renderer.RendererPlain.render_ordered_list_close",
}

MDIT_PLAIN_CONSTS = {
}

IMPORT_MODULES = ['mdit_plain', 'mdit_plain.renderer']
IMPORT_CHECK = r"(?<![\w.])(?:mdit_plain)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MDIT_PLAIN_HELP = [
    "# mdit_plain - مكتبة mdit_plain للغة APL",
]

_MDIT_PLAIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mdit_plain_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MDIT_PLAIN_CONSTS:
        return MDIT_PLAIN_CONSTS[word]
    if word in MDIT_PLAIN_FUNCS:
        return MDIT_PLAIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MDIT_PLAIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MDIT_PLAIN_TOKEN.sub(_mdit_plain_replace, text)
