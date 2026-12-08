"""مولّد تلقائياً — مكتبة s3lib لـ APL.

مكتبة s3lib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية s3lib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

S3LIB_FUNCS = {
    "س_3_ليب_S_3_بيت_تدفق": "s3lib.S3ByteStream",
    "س_3_ليب_S_3_بيت_تدفق_اقرأ": "s3lib.S3ByteStream.read",
    "س_3_ليب_بريكونديتيون_فيليد": "s3lib.PreconditionFailed",
    "س_3_ليب_بوت_نتيجة": "s3lib.PutResult",
    "س_3_ليب_بول_كونيكتيون_بول": "s3lib.pool.ConnectionPool",
    "س_3_ليب_بول_كونيكتيون_بول_أغلق": "s3lib.pool.ConnectionPool.close",
    "س_3_ليب_بول_كونيكتيون_بول_إحصاءات": "s3lib.pool.ConnectionPool.stats",
    "س_3_ليب_بول_كونيكتيون_بول_ليس": "s3lib.pool.ConnectionPool.lease",
    "س_3_ليب_بول_كونيكتيون_ليس": "s3lib.pool.ConnectionLease",
    "س_3_ليب_سيجف_4_إنشاء_كانونيكال_ريكويست": "s3lib.sigv4.create_canonical_request",
    "س_3_ليب_سيجف_4_إنشاء_نص_إلى_سيجن": "s3lib.sigv4.create_string_to_sign",
    "س_3_ليب_سيجف_4_جلب_تاريخ": "s3lib.sigv4.get_date",
    "س_3_ليب_سيجف_4_جلب_تيميستامب": "s3lib.sigv4.get_timestamp",
    "س_3_ليب_سيجف_4_ديريف_سيجنينج_مفتاح": "s3lib.sigv4.derive_signing_key",
    "س_3_ليب_سيجف_4_سيجن_ريكويست_ف_4": "s3lib.sigv4.sign_request_v4",
    "س_3_ليب_سيجف_4_كالكولات_سيجناتور": "s3lib.sigv4.calculate_signature",
    "س_3_ليب_سيجف_4_هاش_بيلود": "s3lib.sigv4.hash_payload",
    "س_3_ليب_سيجن": "s3lib.sign",
    "س_3_ليب_سيجن_كونتينت": "s3lib.sign_content",
    "س_3_ليب_سيجن_كونتينت_يف_بوسيبل": "s3lib.sign_content_if_possible",
    "س_3_ليب_شا_256_هيكس_إلى_أساس_64": "s3lib.sha256_hex_to_base64",
    "س_3_ليب_كالكولات_تشيكسوم": "s3lib.calculate_checksum",
    "س_3_ليب_كالكولات_تشيكسوم_يف_بوسيبل": "s3lib.calculate_checksum_if_possible",
    "س_3_ليب_كونيكتيون": "s3lib.Connection",
    "س_3_ليب_كونيكتيون_إحصاءات": "s3lib.Connection.stats",
    "س_3_ليب_كونيكتيون_احذف_وبجيكت": "s3lib.Connection.delete_object",
    "س_3_ليب_كونيكتيون_احذف_وبجيكتس": "s3lib.Connection.delete_objects",
    "س_3_ليب_كونيكتيون_انسخ_وبجيكت": "s3lib.Connection.copy_object",
    "س_3_ليب_كونيكتيون_بوت_وبجيكت": "s3lib.Connection.put_object",
    "س_3_ليب_كونيكتيون_بوت_وبجيكت_2": "s3lib.Connection.put_object2",
    "س_3_ليب_كونيكتيون_جلب_وبجيكت": "s3lib.Connection.get_object",
    "س_3_ليب_كونيكتيون_جلب_وبجيكت_2": "s3lib.Connection.get_object2",
    "س_3_ليب_كونيكتيون_جلب_وبجيكت_ورل": "s3lib.Connection.get_object_url",
    "س_3_ليب_كونيكتيون_رأس_وبجيكت": "s3lib.Connection.head_object",
    "س_3_ليب_كونيكتيون_قائمة_بوكيت": "s3lib.Connection.list_bucket",
    "س_3_ليب_كونيكتيون_قائمة_بوكيت_2": "s3lib.Connection.list_bucket2",
    "س_3_ليب_كونيكتيون_قائمة_بوكيتس": "s3lib.Connection.list_buckets",
    "س_3_ليب_كونيكتيون_ليفيسيكل_خطأ": "s3lib.ConnectionLifecycleError",
    "س_3_ليب_كونيكتيون_هل_ريدي": "s3lib.Connection.is_ready",
    "س_3_ليب_وتيلس_باتشيفي": "s3lib.utils.batchify",
    "س_3_ليب_وتيلس_جلب_نص_إلى_سيجن": "s3lib.utils.get_string_to_sign",
    "س_3_ليب_وتيلس_خذ": "s3lib.utils.take",
    "س_3_ليب_وتيلس_ريس_هتب_ريسب_خطأ": "s3lib.utils.raise_http_resp_error",
    "س_3_ليب_وتيلس_قسّم_ارجس": "s3lib.utils.split_args",
    "س_3_ليب_وتيلس_قسّم_هيديرس": "s3lib.utils.split_headers",
}

S3LIB_CONSTS = {
    "س_3_ليب_API_فيرسيون": "s3lib.API_VERSION",
    "س_3_ليب_DEBUG": "s3lib.DEBUG",
    "س_3_ليب_KEY_PATH": "s3lib.KEY_PATH",
    "س_3_ليب_LIST_بوكيت_KEY": "s3lib.LIST_BUCKET_KEY",
    "س_3_ليب_NO_كونتينت": "s3lib.NO_CONTENT",
    "س_3_ليب_OK": "s3lib.OK",
    "س_3_ليب_ST_SIZE": "s3lib.ST_SIZE",
}

IMPORT_MODULES = ['s3lib', 's3lib.pool', 's3lib.sigv4', 's3lib.utils']
IMPORT_CHECK = r"(?<![\w.])(?:s3lib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

S3LIB_HELP = [
    "# s3lib - مكتبة s3lib للغة APL",
]

_S3LIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _s3lib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in S3LIB_CONSTS:
        return S3LIB_CONSTS[word]
    if word in S3LIB_FUNCS:
        return S3LIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def S3LIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _S3LIB_TOKEN.sub(_s3lib_replace, text)
