"""مولّد تلقائياً — مكتبة pytest_spark لـ APL.

مكتبة pytest_spark للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_spark، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_SPARK_FUNCS = {
    "بيتيست_سبارك_إعداد_سبارك_إعداد_بويلدير": "pytest_spark.config.SparkConfigBuilder",
    "بيتيست_سبارك_إعداد_سبارك_إعداد_بويلدير_جلب": "pytest_spark.config.SparkConfigBuilder.get",
    "بيتيست_سبارك_إعداد_سبارك_إعداد_بويلدير_هل_سبارك_كونيكت": "pytest_spark.config.SparkConfigBuilder.is_spark_connect",
    "بيتيست_سبارك_إعداد_سبارك_إعداد_بويلدير_ينيتياليز": "pytest_spark.config.SparkConfigBuilder.initialize",
    "بيتيست_سبارك_بيتيست_ادوبتيون": "pytest_spark.pytest_addoption",
    "بيتيست_سبارك_بيتيست_ريبورت_هيدير": "pytest_spark.pytest_report_header",
    "بيتيست_سبارك_بيتيست_كونفيجور": "pytest_spark.pytest_configure",
    "بيتيست_سبارك_فيكستوريس_سبارك_سيسيون": "pytest_spark.fixtures.spark_session",
    "بيتيست_سبارك_فيكستوريس_سبارك_كونتيكست": "pytest_spark.fixtures.spark_context",
    "بيتيست_سبارك_هوم_سبارك_هوم": "pytest_spark.home.SparkHome",
    "بيتيست_سبارك_وتيل_ريدوك_تسجيل": "pytest_spark.util.reduce_logging",
}

PYTEST_SPARK_CONSTS = {
}

IMPORT_MODULES = ['pytest_spark', 'pytest_spark.config', 'pytest_spark.fixtures', 'pytest_spark.home', 'pytest_spark.util']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_spark)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_SPARK_HELP = [
    "# pytest_spark - مكتبة pytest_spark للغة APL",
]

_PYTEST_SPARK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_spark_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_SPARK_CONSTS:
        return PYTEST_SPARK_CONSTS[word]
    if word in PYTEST_SPARK_FUNCS:
        return PYTEST_SPARK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_SPARK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_SPARK_TOKEN.sub(_pytest_spark_replace, text)
