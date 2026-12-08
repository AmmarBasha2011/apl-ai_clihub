"""مولّد تلقائياً — مكتبة ai_clihub لـ APL.

مكتبة clihub للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية clihub، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AI_CLIHUB_FUNCS = {
    "كليهوب_اب_CLI_هوب_خطأ": "clihub.app.CLIHubError",
    "كليهوب_اب_أضف_كومون_جسون_علم": "clihub.app.add_common_json_flag",
    "كليهوب_اب_اقرأ_جسون": "clihub.app.read_json",
    "كليهوب_اب_اكتب_جسون": "clihub.app.write_json",
    "كليهوب_اب_بارس_ستيبس": "clihub.app.parse_steps",
    "كليهوب_اب_بارس_مفتاح_قيم": "clihub.app.parse_key_values",
    "كليهوب_اب_بارس_ينبوتس": "clihub.app.parse_inputs",
    "كليهوب_اب_بروب_فاريانتس": "clihub.app.probe_variants",
    "كليهوب_اب_بريتي_برينت": "clihub.app.pretty_print",
    "كليهوب_اب_برينت_تول": "clihub.app.print_tool",
    "كليهوب_اب_برينت_سيناريو": "clihub.app.print_scenario",
    "كليهوب_اب_برينت_كومباكت_عناصر": "clihub.app.print_compact_items",
    "كليهوب_اب_بويلد_بارسير": "clihub.app.build_parser",
    "كليهوب_اب_بويلد_تول_ريكورد": "clihub.app.build_tool_record",
    "كليهوب_اب_بويلد_سيناريو_فروم_ارجس": "clihub.app.build_scenario_from_args",
    "كليهوب_اب_توكينيز": "clihub.app.tokenize",
    "كليهوب_اب_تول_ديفاولتس": "clihub.app.tool_defaults",
    "كليهوب_اب_جد_عنصر_فور_شو": "clihub.app.find_item_for_show",
    "كليهوب_اب_جد_لوكال_هوب": "clihub.app.find_local_hub",
    "كليهوب_اب_جويس_سوماري": "clihub.app.guess_summary",
    "كليهوب_اب_حمّل_مانيفيست_ملف": "clihub.app.load_manifest_file",
    "كليهوب_اب_ريجيستري": "clihub.app.Registry",
    "كليهوب_اب_ريجيستري_احذف_مانيفيست": "clihub.app.Registry.remove_manifest",
    "كليهوب_اب_ريجيستري_اكتب_مانيفيست": "clihub.app.Registry.write_manifest",
    "كليهوب_اب_ريجيستري_جد_تول_حسب_كوماند": "clihub.app.Registry.find_tool_by_command",
    "كليهوب_اب_ريجيستري_جلب_مانيفيست": "clihub.app.Registry.get_manifest",
    "كليهوب_اب_ريجيستري_حمّل_كوليكتيون": "clihub.app.Registry.load_collection",
    "كليهوب_اب_ريجيستري_كوليكتيون_مسار": "clihub.app.Registry.collection_path",
    "كليهوب_اب_ريجيستري_هوب_إعداد": "clihub.app.Registry.hub_config",
    "كليهوب_اب_ريجيستري_ينسور_روت": "clihub.app.Registry.ensure_root",
    "كليهوب_اب_ريسولف_تول_فور_يكسيك": "clihub.app.resolve_tool_for_exec",
    "كليهوب_اب_ريسولف_ستيب_كوماند": "clihub.app.resolve_step_command",
    "كليهوب_اب_ريسولف_عناصر": "clihub.app.resolve_items",
    "كليهوب_اب_ريسولف_يكسيكوتابل": "clihub.app.resolve_executable",
    "كليهوب_اب_ريفريش_تول_مانيفيست": "clihub.app.refresh_tool_manifest",
    "كليهوب_اب_ريندير_تيمبلات": "clihub.app.render_template",
    "كليهوب_اب_ريندير_سيناريو_بلان": "clihub.app.render_scenario_plan",
    "كليهوب_اب_ستريب_انسي": "clihub.app.strip_ansi",
    "كليهوب_اب_سكور_طابق": "clihub.app.score_match",
    "كليهوب_اب_سلوجيفي": "clihub.app.slugify",
    "كليهوب_اب_سيناريو_ديفاولتس": "clihub.app.scenario_defaults",
    "كليهوب_اب_شغّل_كوماند": "clihub.app.run_command",
    "كليهوب_اب_فاليدات_تول": "clihub.app.validate_tool",
    "كليهوب_اب_فاليدات_سيناريو": "clihub.app.validate_scenario",
    "كليهوب_اب_كومباكت_تول": "clihub.app.compact_tool",
    "كليهوب_اب_كومباكت_سيناريو": "clihub.app.compact_scenario",
    "كليهوب_اب_مين": "clihub.app.main",
    "كليهوب_اب_نص_فيلدس_فور_طابق": "clihub.app.text_fields_for_match",
    "كليهوب_اب_نورماليز_نص_بلوك": "clihub.app.normalize_text_block",
    "كليهوب_اب_هاندل_دوكتور": "clihub.app.handle_doctor",
    "كليهوب_اب_هاندل_ريجيستير": "clihub.app.handle_register",
    "كليهوب_اب_هاندل_ريسولف": "clihub.app.handle_resolve",
    "كليهوب_اب_هاندل_ريفريش": "clihub.app.handle_refresh",
    "كليهوب_اب_هاندل_سيناريو_ريجيستير": "clihub.app.handle_scenario_register",
    "كليهوب_اب_هاندل_سيناريو_شغّل": "clihub.app.handle_scenario_run",
    "كليهوب_اب_هاندل_سيناريو_شو": "clihub.app.handle_scenario_show",
    "كليهوب_اب_هاندل_سيناريو_فاليدات": "clihub.app.handle_scenario_validate",
    "كليهوب_اب_هاندل_سيناريو_قائمة": "clihub.app.handle_scenario_list",
    "كليهوب_اب_هاندل_سيناريو_ونريجيستير": "clihub.app.handle_scenario_unregister",
    "كليهوب_اب_هاندل_شو": "clihub.app.handle_show",
    "كليهوب_اب_هاندل_قائمة": "clihub.app.handle_list",
    "كليهوب_اب_هاندل_مانيفيست": "clihub.app.handle_manifest",
    "كليهوب_اب_هاندل_ونريجيستير": "clihub.app.handle_unregister",
    "كليهوب_اب_هاندل_يكسيك": "clihub.app.handle_exec",
    "كليهوب_اب_هاندل_ينسبيكت": "clihub.app.handle_inspect",
    "كليهوب_اب_هاندل_ينيت": "clihub.app.handle_init",
    "كليهوب_اب_هوب_كونتيكست": "clihub.app.HubContext",
    "كليهوب_اب_هوب_كونتيكست_ديسكوفير": "clihub.app.HubContext.discover",
    "كليهوب_اب_وتك_نو": "clihub.app.utc_now",
    "كليهوب_اب_يكستراكت_وساج_أسطر": "clihub.app.extract_usage_lines",
    "كليهوب_اب_يكسيكوت_بلان": "clihub.app.execute_plan",
    "كليهوب_اب_ينسبيكت_كوماند": "clihub.app.inspect_command",
    "كليهوب_اب_ينسور_هوب_لياوت": "clihub.app.ensure_hub_layout",
    "كليهوب_اب_ينفير_كيوردس": "clihub.app.infer_keywords",
}

AI_CLIHUB_CONSTS = {
    "كليهوب_اب_ستشيما_فيرسيون": "clihub.app.SCHEMA_VERSION",
}

IMPORT_MODULES = ['clihub', 'clihub.app']
IMPORT_CHECK = r"(?<![\w.])(?:clihub)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AI_CLIHUB_HELP = [
    "# ai_clihub - مكتبة clihub للغة APL",
]

_AI_CLIHUB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ai_clihub_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AI_CLIHUB_CONSTS:
        return AI_CLIHUB_CONSTS[word]
    if word in AI_CLIHUB_FUNCS:
        return AI_CLIHUB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AI_CLIHUB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AI_CLIHUB_TOKEN.sub(_ai_clihub_replace, text)
