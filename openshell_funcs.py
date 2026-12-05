"""مولّد تلقائياً — مكتبة openshell لـ APL.

مكتبة openshell للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openshell، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENSHELL_FUNCS = {
    "وبينشيل_بروفيديرس_بروفيدير_كريدينتيال_قيمة": "openshell.providers.ProviderCredentialValue",
    "وبينشيل_بروفيديرس_بروفيدير_كلينت": "openshell.providers.ProviderClient",
    "وبينشيل_بروفيديرس_بروفيدير_كلينت_جلب_كريدينتيالس": "openshell.providers.ProviderClient.get_credentials",
    "وبينشيل_بروفيديرس_بروفيدير_كلينت_فروم_ساندبوكس_كلينت": "openshell.providers.ProviderClient.from_sandbox_client",
    "وبينشيل_ساندبوكس_باج": "openshell.sandbox.Page",
    "وبينشيل_ساندبوكس_باجير": "openshell.sandbox.Pager",
    "وبينشيل_ساندبوكس_باجير_كل": "openshell.sandbox.Pager.all",
    "وبينشيل_ساندبوكس_تلس_إعداد": "openshell.sandbox.TlsConfig",
    "وبينشيل_ساندبوكس_ساندبوكس": "openshell.sandbox.Sandbox",
    "وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت": "openshell.sandbox.SandboxTemplateClient",
    "وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت_إنشاء": "openshell.sandbox.SandboxTemplateClient.create",
    "وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت_احذف": "openshell.sandbox.SandboxTemplateClient.delete",
    "وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت_جلب": "openshell.sandbox.SandboxTemplateClient.get",
    "وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت_فروم_ساندبوكس_كلينت": "openshell.sandbox.SandboxTemplateClient.from_sandbox_client",
    "وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت_قائمة": "openshell.sandbox.SandboxTemplateClient.list",
    "وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت_قائمة_فور_كل_وركسباسيس": "openshell.sandbox.SandboxTemplateClient.list_for_all_workspaces",
    "وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت_قائمة_كل": "openshell.sandbox.SandboxTemplateClient.list_all",
    "وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت_قائمة_كل_فور_كل_وركسباسيس": "openshell.sandbox.SandboxTemplateClient.list_all_for_all_workspaces",
    "وبينشيل_ساندبوكس_ساندبوكس_خطأ": "openshell.sandbox.SandboxError",
    "وبينشيل_ساندبوكس_ساندبوكس_ريف": "openshell.sandbox.SandboxRef",
    "وبينشيل_ساندبوكس_ساندبوكس_ستاتوس_ريف": "openshell.sandbox.SandboxStatusRef",
    "وبينشيل_ساندبوكس_ساندبوكس_سيسيون": "openshell.sandbox.SandboxSession",
    "وبينشيل_ساندبوكس_ساندبوكس_سيسيون_إيقاف": "openshell.sandbox.SandboxSession.stop",
    "وبينشيل_ساندبوكس_ساندبوكس_سيسيون_احذف": "openshell.sandbox.SandboxSession.delete",
    "وبينشيل_ساندبوكس_ساندبوكس_سيسيون_بدء": "openshell.sandbox.SandboxSession.start",
    "وبينشيل_ساندبوكس_ساندبوكس_سيسيون_ريسوم": "openshell.sandbox.SandboxSession.resume",
    "وبينشيل_ساندبوكس_ساندبوكس_سيسيون_سوسبيند": "openshell.sandbox.SandboxSession.suspend",
    "وبينشيل_ساندبوكس_ساندبوكس_سيسيون_يكسيك": "openshell.sandbox.SandboxSession.exec",
    "وبينشيل_ساندبوكس_ساندبوكس_سيسيون_يكسيك_بيثون": "openshell.sandbox.SandboxSession.exec_python",
    "وبينشيل_ساندبوكس_ساندبوكس_شرط_ريف": "openshell.sandbox.SandboxConditionRef",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت": "openshell.sandbox.SandboxClient",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_أغلق": "openshell.sandbox.SandboxClient.close",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_إنشاء": "openshell.sandbox.SandboxClient.create",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_إنشاء_سيسيون": "openshell.sandbox.SandboxClient.create_session",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_إنشاء_سيسيون_فروم_تيمبلات": "openshell.sandbox.SandboxClient.create_session_from_template",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_إنشاء_فروم_تيمبلات": "openshell.sandbox.SandboxClient.create_from_template",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_إيقاف": "openshell.sandbox.SandboxClient.stop",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_احذف": "openshell.sandbox.SandboxClient.delete",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_انتظار_ديليتيد": "openshell.sandbox.SandboxClient.wait_deleted",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_انتظار_ريدي": "openshell.sandbox.SandboxClient.wait_ready",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_انتظار_ستوبيد": "openshell.sandbox.SandboxClient.wait_stopped",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_انتظار_سوسبينديد": "openshell.sandbox.SandboxClient.wait_suspended",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_بدء": "openshell.sandbox.SandboxClient.start",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_بروفيديرس": "openshell.sandbox.SandboxClient.providers",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_جلب": "openshell.sandbox.SandboxClient.get",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_جلب_سيسيون": "openshell.sandbox.SandboxClient.get_session",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_ريسوم": "openshell.sandbox.SandboxClient.resume",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_ساندبوكس_تيمبلاتيس": "openshell.sandbox.SandboxClient.sandbox_templates",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_سوسبيند": "openshell.sandbox.SandboxClient.suspend",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_فروم_اكتيف_كلوستير": "openshell.sandbox.SandboxClient.from_active_cluster",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_قائمة": "openshell.sandbox.SandboxClient.list",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_قائمة_فور_كل_وركسباسيس": "openshell.sandbox.SandboxClient.list_for_all_workspaces",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_قائمة_كل": "openshell.sandbox.SandboxClient.list_all",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_قائمة_كل_فور_كل_وركسباسيس": "openshell.sandbox.SandboxClient.list_all_for_all_workspaces",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_قائمة_يدس": "openshell.sandbox.SandboxClient.list_ids",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_قائمة_يدس_فور_كل_وركسباسيس": "openshell.sandbox.SandboxClient.list_ids_for_all_workspaces",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_هيلث": "openshell.sandbox.SandboxClient.health",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_يكسيك": "openshell.sandbox.SandboxClient.exec",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_يكسيك_بيثون": "openshell.sandbox.SandboxClient.exec_python",
    "وبينشيل_ساندبوكس_ساندبوكس_كلينت_يكسيك_تدفق": "openshell.sandbox.SandboxClient.exec_stream",
    "وبينشيل_ساندبوكس_ساندبوكس_وركلود_تيمبلات_بروفينانك_ريف": "openshell.sandbox.SandboxWorkloadTemplateProvenanceRef",
    "وبينشيل_ساندبوكس_ساندبوكس_يكسيك": "openshell.sandbox.Sandbox.exec",
    "وبينشيل_ساندبوكس_ساندبوكس_يكسيك_بيثون": "openshell.sandbox.Sandbox.exec_python",
    "وبينشيل_ساندبوكس_سيرفيك_اوثوريزاتيون_نمط": "openshell.sandbox.ServiceAuthorizationMode",
    "وبينشيل_ساندبوكس_سيرفيك_يكسبوسور": "openshell.sandbox.ServiceExposure",
    "وبينشيل_ساندبوكس_كلينت_كريدينتيالس_اوث": "openshell.sandbox.ClientCredentialsAuth",
    "وبينشيل_ساندبوكس_وركسباك_ريف": "openshell.sandbox.WorkspaceRef",
    "وبينشيل_ساندبوكس_وركسباك_كلينت": "openshell.sandbox.WorkspaceClient",
    "وبينشيل_ساندبوكس_وركسباك_كلينت_إنشاء": "openshell.sandbox.WorkspaceClient.create",
    "وبينشيل_ساندبوكس_وركسباك_كلينت_احذف": "openshell.sandbox.WorkspaceClient.delete",
    "وبينشيل_ساندبوكس_وركسباك_كلينت_جلب": "openshell.sandbox.WorkspaceClient.get",
    "وبينشيل_ساندبوكس_وركسباك_كلينت_فروم_ساندبوكس_كلينت": "openshell.sandbox.WorkspaceClient.from_sandbox_client",
    "وبينشيل_ساندبوكس_وركسباك_كلينت_قائمة": "openshell.sandbox.WorkspaceClient.list",
    "وبينشيل_ساندبوكس_وركسباك_كلينت_قائمة_كل": "openshell.sandbox.WorkspaceClient.list_all",
    "وبينشيل_ساندبوكس_يكسيك_مقطع": "openshell.sandbox.ExecChunk",
    "وبينشيل_ساندبوكس_يكسيك_نتيجة": "openshell.sandbox.ExecResult",
    "وبينشيل_موتاتيونس_ديليتيون_اوتكوم": "openshell.mutations.DeletionOutcome",
    "وبينشيل_موتاتيونس_ديليتيون_نتيجة": "openshell.mutations.DeletionResult",
    "وبينشيل_يرورس_جاتيوي_خطأ": "openshell.errors.GatewayError",
    "وبينشيل_يرورس_جاتيوي_خطأ_ديتيلس": "openshell.errors.GatewayError.details",
    "وبينشيل_يرورس_جاتيوي_خطأ_كود": "openshell.errors.GatewayError.code",
    "وبينشيل_يرورس_خطأ_معلومات": "openshell.errors.ErrorInfo",
    "وبينشيل_يرورس_فروم_جربك_خطأ": "openshell.errors.from_grpc_error",
    "وبينشيل_يرورس_فيلد_فيولاتيون": "openshell.errors.FieldViolation",
}

OPENSHELL_CONSTS = {
    "وبينشيل_بروفيديرس_TYPE_تشيكينج": "openshell.providers.TYPE_CHECKING",
    "وبينشيل_ساندبوكس_TYPE_تشيكينج": "openshell.sandbox.TYPE_CHECKING",
    "وبينشيل_ساندبوكس_سيرفيك_اوثوريزاتيون_نمط_STRIP": "openshell.sandbox.ServiceAuthorizationMode.STRIP",
    "وبينشيل_ساندبوكس_سيرفيك_اوثوريزاتيون_نمط_بيرير_باسثراوغ": "openshell.sandbox.ServiceAuthorizationMode.BEARER_PASSTHROUGH",
    "وبينشيل_موتاتيونس_ديليتيون_اوتكوم_اكسيبتيد": "openshell.mutations.DeletionOutcome.ACCEPTED",
    "وبينشيل_موتاتيونس_ديليتيون_اوتكوم_الريدي_ابسينت": "openshell.mutations.DeletionOutcome.ALREADY_ABSENT",
    "وبينشيل_موتاتيونس_ديليتيون_اوتكوم_كومبليتيد": "openshell.mutations.DeletionOutcome.COMPLETED",
    "وبينشيل_موتاتيونس_ديليتيون_اوتكوم_ونسبيسيفيد": "openshell.mutations.DeletionOutcome.UNSPECIFIED",
}

IMPORT_MODULES = ['openshell', 'openshell.errors', 'openshell.mutations', 'openshell.providers', 'openshell.sandbox']
IMPORT_CHECK = r"(?<![\w.])(?:openshell)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENSHELL_HELP = [
    "# openshell - مكتبة openshell للغة APL",
]

_OPENSHELL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openshell_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENSHELL_CONSTS:
        return OPENSHELL_CONSTS[word]
    if word in OPENSHELL_FUNCS:
        return OPENSHELL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENSHELL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENSHELL_TOKEN.sub(_openshell_replace, text)
