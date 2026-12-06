"""مولّد تلقائياً — مكتبة uiautomator لـ APL.

مكتبة uiautomator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية uiautomator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UIAUTOMATOR_FUNCS = {
    "وياوتوماتور_U": "uiautomator.U",
    "وياوتوماتور_ادب": "uiautomator.Adb",
    "وياوتوماتور_ادب_ادب": "uiautomator.Adb.adb",
    "وياوتوماتور_ادب_ديفيسيس": "uiautomator.Adb.devices",
    "وياوتوماتور_ادب_ديفيك_سيريال": "uiautomator.Adb.device_serial",
    "وياوتوماتور_ادب_راو_كمد": "uiautomator.Adb.raw_cmd",
    "وياوتوماتور_ادب_فوروارد": "uiautomator.Adb.forward",
    "وياوتوماتور_ادب_فوروارد_قائمة": "uiautomator.Adb.forward_list",
    "وياوتوماتور_ادب_فيرسيون": "uiautomator.Adb.version",
    "وياوتوماتور_ادب_كمد": "uiautomator.Adb.cmd",
    "وياوتوماتور_التالي_لوكال_بورت": "uiautomator.next_local_port",
    "وياوتوماتور_اوتوماتور_ديفيك": "uiautomator.AutomatorDevice",
    "وياوتوماتور_اوتوماتور_ديفيك_امسح_ترافيرسيد_نص": "uiautomator.AutomatorDevice.clear_traversed_text",
    "وياوتوماتور_اوتوماتور_ديفيك_دراج": "uiautomator.AutomatorDevice.drag",
    "وياوتوماتور_اوتوماتور_ديفيك_سكرينشوت": "uiautomator.AutomatorDevice.screenshot",
    "وياوتوماتور_اوتوماتور_ديفيك_سويب": "uiautomator.AutomatorDevice.swipe",
    "وياوتوماتور_اوتوماتور_ديفيك_سويب_بوينتس": "uiautomator.AutomatorDevice.swipePoints",
    "وياوتوماتور_اوتوماتور_ديفيك_فريز_روتاتيون": "uiautomator.AutomatorDevice.freeze_rotation",
    "وياوتوماتور_اوتوماتور_ديفيك_فرّغ": "uiautomator.AutomatorDevice.dump",
    "وياوتوماتور_اوتوماتور_ديفيك_كليك": "uiautomator.AutomatorDevice.click",
    "وياوتوماتور_اوتوماتور_ديفيك_لونج_كليك": "uiautomator.AutomatorDevice.long_click",
    "وياوتوماتور_اوتوماتور_ديفيك_ناميد_وي_وبجيكت": "uiautomator.AutomatorDeviceNamedUiObject",
    "وياوتوماتور_اوتوماتور_ديفيك_ناميد_وي_وبجيكت_تشيلد": "uiautomator.AutomatorDeviceNamedUiObject.child",
    "وياوتوماتور_اوتوماتور_ديفيك_ناميد_وي_وبجيكت_سيبلينج": "uiautomator.AutomatorDeviceNamedUiObject.sibling",
    "وياوتوماتور_اوتوماتور_ديفيك_نوم": "uiautomator.AutomatorDevice.sleep",
    "وياوتوماتور_اوتوماتور_ديفيك_واتشير": "uiautomator.AutomatorDevice.watcher",
    "وياوتوماتور_اوتوماتور_ديفيك_واكيوب": "uiautomator.AutomatorDevice.wakeup",
    "وياوتوماتور_اوتوماتور_ديفيك_وبجيكت": "uiautomator.AutomatorDeviceObject",
    "وياوتوماتور_اوتوماتور_ديفيك_وبجيكت_تشيلد": "uiautomator.AutomatorDeviceObject.child",
    "وياوتوماتور_اوتوماتور_ديفيك_وبجيكت_تشيلد_حسب_ديسكريبتيون": "uiautomator.AutomatorDeviceObject.child_by_description",
    "وياوتوماتور_اوتوماتور_ديفيك_وبجيكت_تشيلد_حسب_نص": "uiautomator.AutomatorDeviceObject.child_by_text",
    "وياوتوماتور_اوتوماتور_ديفيك_وبجيكت_تشيلد_حسب_ينستانك": "uiautomator.AutomatorDeviceObject.child_by_instance",
    "وياوتوماتور_اوتوماتور_ديفيك_وبجيكت_تشيلد_سيليكتور": "uiautomator.AutomatorDeviceObject.child_selector",
    "وياوتوماتور_اوتوماتور_ديفيك_وبجيكت_دون": "uiautomator.AutomatorDeviceObject.down",
    "وياوتوماتور_اوتوماتور_ديفيك_وبجيكت_سيبلينج": "uiautomator.AutomatorDeviceObject.sibling",
    "وياوتوماتور_اوتوماتور_ديفيك_وبجيكت_فروم_بارينت": "uiautomator.AutomatorDeviceObject.from_parent",
    "وياوتوماتور_اوتوماتور_ديفيك_وبجيكت_وب": "uiautomator.AutomatorDeviceObject.up",
    "وياوتوماتور_اوتوماتور_ديفيك_وبجيكت_يسار": "uiautomator.AutomatorDeviceObject.left",
    "وياوتوماتور_اوتوماتور_ديفيك_وبجيكت_يمين": "uiautomator.AutomatorDeviceObject.right",
    "وياوتوماتور_اوتوماتور_ديفيك_وي_وبجيكت": "uiautomator.AutomatorDeviceUiObject",
    "وياوتوماتور_اوتوماتور_ديفيك_وي_وبجيكت_امسح_نص": "uiautomator.AutomatorDeviceUiObject.clear_text",
    "وياوتوماتور_اوتوماتور_ديفيك_وي_وبجيكت_جيستور": "uiautomator.AutomatorDeviceUiObject.gesture",
    "وياوتوماتور_اوتوماتور_ديفيك_وي_وبجيكت_جيستور_M": "uiautomator.AutomatorDeviceUiObject.gestureM",
    "وياوتوماتور_اوتوماتور_ديفيك_وي_وبجيكت_ضبط_نص": "uiautomator.AutomatorDeviceUiObject.set_text",
    "وياوتوماتور_اوتوماتور_ديفيك_يكسيستس": "uiautomator.AutomatorDevice.exists",
    "وياوتوماتور_اوتوماتور_سيرفير": "uiautomator.AutomatorServer",
    "وياوتوماتور_اوتوماتور_سيرفير_إيقاف": "uiautomator.AutomatorServer.stop",
    "وياوتوماتور_اوتوماتور_سيرفير_بدء": "uiautomator.AutomatorServer.start",
    "وياوتوماتور_اوتوماتور_سيرفير_بوش": "uiautomator.AutomatorServer.push",
    "وياوتوماتور_اوتوماتور_سيرفير_بينج": "uiautomator.AutomatorServer.ping",
    "وياوتوماتور_اوتوماتور_سيرفير_جسونربك_وراب": "uiautomator.AutomatorServer.jsonrpc_wrap",
    "وياوتوماتور_اوتوماتور_سيرفير_سدك_فيرسيون": "uiautomator.AutomatorServer.sdk_version",
    "وياوتوماتور_اوتوماتور_سيرفير_سكرينشوت": "uiautomator.AutomatorServer.screenshot",
    "وياوتوماتور_اوتوماتور_سيرفير_ينستال": "uiautomator.AutomatorServer.install",
    "وياوتوماتور_اوتوماتور_سيرفير_ينستال_اندرويدكس": "uiautomator.AutomatorServer.install_androidx",
    "وياوتوماتور_بارام_إلى_بروبيرتي": "uiautomator.param_to_property",
    "وياوتوماتور_بوينت": "uiautomator.point",
    "وياوتوماتور_جسون_RPC_خطأ": "uiautomator.JsonRPCError",
    "وياوتوماتور_جسون_RPC_كلينت": "uiautomator.JsonRPCClient",
    "وياوتوماتور_جسون_RPC_ميثود": "uiautomator.JsonRPCMethod",
    "وياوتوماتور_جسون_RPC_ميثود_يد": "uiautomator.JsonRPCMethod.id",
    "وياوتوماتور_ريكت": "uiautomator.rect",
    "وياوتوماتور_سيليكتور": "uiautomator.Selector",
    "وياوتوماتور_سيليكتور_تشيلد": "uiautomator.Selector.child",
    "وياوتوماتور_سيليكتور_تشيلد_سيليكتور": "uiautomator.Selector.child_selector",
    "وياوتوماتور_سيليكتور_سيبلينج": "uiautomator.Selector.sibling",
    "وياوتوماتور_سيليكتور_فروم_بارينت": "uiautomator.Selector.from_parent",
    "وياوتوماتور_سيليكتور_كلون": "uiautomator.Selector.clone",
    "وياوتوماتور_نوت_فاوند_هاندلير": "uiautomator.NotFoundHandler",
    "وياوتوماتور_ينتيرسيكت": "uiautomator.intersect",
}

UIAUTOMATOR_CONSTS = {
    "وياوتوماتور_LOCAL_PORT": "uiautomator.LOCAL_PORT",
    "وياوتوماتور_ديفيك_PORT": "uiautomator.DEVICE_PORT",
}

IMPORT_MODULES = ['uiautomator']
IMPORT_CHECK = r"(?<![\w.])(?:uiautomator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UIAUTOMATOR_HELP = [
    "# uiautomator - مكتبة uiautomator للغة APL",
]

_UIAUTOMATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _uiautomator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UIAUTOMATOR_CONSTS:
        return UIAUTOMATOR_CONSTS[word]
    if word in UIAUTOMATOR_FUNCS:
        return UIAUTOMATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UIAUTOMATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UIAUTOMATOR_TOKEN.sub(_uiautomator_replace, text)
