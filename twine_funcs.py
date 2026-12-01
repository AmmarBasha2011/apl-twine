"""مولّد تلقائياً — مكتبة twine لـ APL.

نشر الحزم.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية twine، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TWINE_FUNCS = {
    "توين_اوث_بريفات": "twine.auth.Private",
    "توين_اوث_بريفات_برومبت": "twine.auth.Private.prompt",
    "توين_اوث_تروستيد_بوبليشينج_اوثينتيكاتور": "twine.auth.TrustedPublishingAuthenticator",
    "توين_اوث_تروستيد_بوبليشينج_توكين": "twine.auth.TrustedPublishingToken",
    "توين_اوث_تروستيد_بوبليشينج_توكين_ريتريفال_خطأ": "twine.auth.TrustedPublishingTokenRetrievalError",
    "توين_اوث_ريسولفير": "twine.auth.Resolver",
    "توين_اوث_ريسولفير_باسورد_فروم_كيرينج_ور_تروستيد_بوبليشينج_ور_برومبت": "twine.auth.Resolver.password_from_keyring_or_trusted_publishing_or_prompt",
    "توين_اوث_ريسولفير_برومبت": "twine.auth.Resolver.prompt",
    "توين_اوث_ريسولفير_تشوس": "twine.auth.Resolver.choose",
    "توين_اوث_ريسولفير_جلب_باسورد_فروم_كيرينج": "twine.auth.Resolver.get_password_from_keyring",
    "توين_اوث_ريسولفير_جلب_وسيرنام_فروم_كيرينج": "twine.auth.Resolver.get_username_from_keyring",
    "توين_اوث_ريسولفير_ماك_تروستيد_بوبليشينج_توكين": "twine.auth.Resolver.make_trusted_publishing_token",
    "توين_اوث_ريسولفير_هل_بيبي": "twine.auth.Resolver.is_pypi",
    "توين_اوث_ريسولفير_وسيرنام_فروم_كيرينج_ور_برومبت": "twine.auth.Resolver.username_from_keyring_or_prompt",
    "توين_اوث_كريدينتيال_ينبوت": "twine.auth.CredentialInput",
    "توين_باكاج_باكاج_ملف": "twine.package.PackageFile",
    "توين_باكاج_باكاج_ملف_أضف_اتيستاتيونس": "twine.package.PackageFile.add_attestations",
    "توين_باكاج_باكاج_ملف_أضف_جبج_سيجناتور": "twine.package.PackageFile.add_gpg_signature",
    "توين_باكاج_باكاج_ملف_سيجن": "twine.package.PackageFile.sign",
    "توين_باكاج_باكاج_ملف_شغّل_جبج": "twine.package.PackageFile.run_gpg",
    "توين_باكاج_باكاج_ملف_فروم_فيلينام": "twine.package.PackageFile.from_filename",
    "توين_باكاج_باكاج_ملف_ميتاداتا_ديكتيوناري": "twine.package.PackageFile.metadata_dictionary",
    "توين_باكاج_باكاج_ميتاداتا": "twine.package.PackageMetadata",
    "توين_باكاج_هاش_ماناجير": "twine.package.HashManager",
    "توين_باكاج_هاش_ماناجير_هاش": "twine.package.HashManager.hash",
    "توين_باكاج_هاش_ماناجير_هيكسديجيست": "twine.package.HashManager.hexdigest",
    "توين_باكاج_هيكسديجيست": "twine.package.Hexdigest",
    "توين_ديستريبوتيون_ديستريبوتيون": "twine.distribution.Distribution",
    "توين_ديستريبوتيون_ديستريبوتيون_اقرأ": "twine.distribution.Distribution.read",
    "توين_ريبوسيتوري_ريبوسيتوري": "twine.repository.Repository",
    "توين_ريبوسيتوري_ريبوسيتوري_أغلق": "twine.repository.Repository.close",
    "توين_ريبوسيتوري_ريبوسيتوري_باكاج_هل_وبلوديد": "twine.repository.Repository.package_is_uploaded",
    "توين_ريبوسيتوري_ريبوسيتوري_ريجيستير": "twine.repository.Repository.register",
    "توين_ريبوسيتوري_ريبوسيتوري_ريليس_ورلس": "twine.repository.Repository.release_urls",
    "توين_ريبوسيتوري_ريبوسيتوري_ضبط_سيرتيفيكات_اوثوريتي": "twine.repository.Repository.set_certificate_authority",
    "توين_ريبوسيتوري_ريبوسيتوري_ضبط_كلينت_سيرتيفيكات": "twine.repository.Repository.set_client_certificate",
    "توين_ريبوسيتوري_ريبوسيتوري_فيريفي_باكاج_ينتيجريتي": "twine.repository.Repository.verify_package_integrity",
    "توين_ريبوسيتوري_ريبوسيتوري_وبلود": "twine.repository.Repository.upload",
    "توين_سديست_S_ديست": "twine.sdist.SDist",
    "توين_سديست_اضمم_S_ديست": "twine.sdist.ZipSDist",
    "توين_سديست_اضمم_S_ديست_اقرأ": "twine.sdist.ZipSDist.read",
    "توين_سديست_تار_جز_S_ديست": "twine.sdist.TarGzSDist",
    "توين_سديست_تار_جز_S_ديست_اقرأ": "twine.sdist.TarGzSDist.read",
    "توين_سيتينجس_سيتينجس": "twine.settings.Settings",
    "توين_سيتينجس_سيتينجس_إنشاء_ريبوسيتوري": "twine.settings.Settings.create_repository",
    "توين_سيتينجس_سيتينجس_تشيك_ريبوسيتوري_ورل": "twine.settings.Settings.check_repository_url",
    "توين_سيتينجس_سيتينجس_ريجيستير_ارجبارس_ارجومينتس": "twine.settings.Settings.register_argparse_arguments",
    "توين_سيتينجس_سيتينجس_فروم_ارجبارس": "twine.settings.Settings.from_argparse",
    "توين_سيتينجس_سيتينجس_فيريفي_فيتور_كابابيليتي": "twine.settings.Settings.verify_feature_capability",
    "توين_كلي_ديب_فيرسيونس": "twine.cli.dep_versions",
    "توين_كلي_ديسباتش": "twine.cli.dispatch",
    "توين_كلي_قائمة_ديبيندينسيس_اند_فيرسيونس": "twine.cli.list_dependencies_and_versions",
    "توين_كلي_كونفيجور_اوتبوت": "twine.cli.configure_output",
    "توين_كوماندس_تشيك_تشيك": "twine.commands.check.check",
    "توين_كوماندس_تشيك_مين": "twine.commands.check.main",
    "توين_كوماندس_ريجيستير_ريجيستير": "twine.commands.register.register",
    "توين_كوماندس_ريجيستير_مين": "twine.commands.register.main",
    "توين_كوماندس_وبلود_سكيب_وبلود": "twine.commands.upload.skip_upload",
    "توين_كوماندس_وبلود_مين": "twine.commands.upload.main",
    "توين_كوماندس_وبلود_وبلود": "twine.commands.upload.upload",
    "توين_كوماندس_ينبوتس": "twine.commands.Inputs",
    "توين_وتيلس_تشيك_ستاتوس_كود": "twine.utils.check_status_code",
    "توين_وتيلس_جلب_إعداد": "twine.utils.get_config",
    "توين_وتيلس_جلب_ريبوسيتوري_فروم_إعداد": "twine.utils.get_repository_from_config",
    "توين_وتيلس_جلب_ملف_حجم": "twine.utils.get_file_size",
    "توين_وتيلس_جلب_وسيرباس_قيمة": "twine.utils.get_userpass_value",
    "توين_وتيلس_سانيتيز_ورل": "twine.utils.sanitize_url",
    "توين_وتيلس_ماك_ريكويستس_سيسيون": "twine.utils.make_requests_session",
    "توين_وتيلس_نورماليز_ريبوسيتوري_ورل": "twine.utils.normalize_repository_url",
    "توين_وتيلس_ينفيرونمينت_افتراضي": "twine.utils.EnvironmentDefault",
    "توين_وتيلس_ينفيرونمينت_علم": "twine.utils.EnvironmentFlag",
    "توين_وتيلس_ينفيرونمينت_علم_منطقي_فروم_ينف": "twine.utils.EnvironmentFlag.bool_from_env",
    "توين_وهيل_وهيل": "twine.wheel.Wheel",
    "توين_وهيل_وهيل_اقرأ": "twine.wheel.Wheel.read",
    "توين_وهيل_وهيل_جد_كانديدات_ميتاداتا_فيليس": "twine.wheel.Wheel.find_candidate_metadata_files",
    "توين_يكسيبتيونس_باكاج_نوت_فاوند": "twine.exceptions.PackageNotFound",
    "توين_يكسيبتيونس_تروستيد_بوبليشينج_فيلور": "twine.exceptions.TrustedPublishingFailure",
    "توين_يكسيبتيونس_توين_استثناء": "twine.exceptions.TwineException",
    "توين_يكسيبتيونس_ريديريكت_ديتيكتيد": "twine.exceptions.RedirectDetected",
    "توين_يكسيبتيونس_ريديريكت_ديتيكتيد_فروم_ارجس": "twine.exceptions.RedirectDetected.from_args",
    "توين_يكسيبتيونس_نون_ينتيراكتيف": "twine.exceptions.NonInteractive",
    "توين_يكسيبتيونس_وبلود_إلى_ديبريكاتيد_بي_PI_ديتيكتيد": "twine.exceptions.UploadToDeprecatedPyPIDetected",
    "توين_يكسيبتيونس_وبلود_إلى_ديبريكاتيد_بي_PI_ديتيكتيد_فروم_ارجس": "twine.exceptions.UploadToDeprecatedPyPIDetected.from_args",
    "توين_يكسيبتيونس_ونابل_إلى_اقرأ_كونفيجوراتيون_ملف": "twine.exceptions.UnableToReadConfigurationFile",
    "توين_يكسيبتيونس_ونريتشابل_ريبوسيتوري_URL_ديتيكتيد": "twine.exceptions.UnreachableRepositoryURLDetected",
    "توين_يكسيبتيونس_ونسوبورتيد_كونفيجوراتيون": "twine.exceptions.UnsupportedConfiguration",
    "توين_يكسيبتيونس_ينفاليد_بي_PI_وبلود_URL": "twine.exceptions.InvalidPyPIUploadURL",
    "توين_يكسيبتيونس_ينفاليد_ديستريبوتيون": "twine.exceptions.InvalidDistribution",
    "توين_يكسيبتيونس_ينفاليد_سيجنينج_كونفيجوراتيون": "twine.exceptions.InvalidSigningConfiguration",
    "توين_يكسيبتيونس_ينفاليد_سيجنينج_يكسيكوتابل": "twine.exceptions.InvalidSigningExecutable",
    "توين_يكسيبتيونس_ينفاليد_كونفيجوراتيون": "twine.exceptions.InvalidConfiguration",
}

TWINE_CONSTS = {
    "توين_اوث_TOKEN_وسيرنام": "twine.auth.TOKEN_USERNAME",
    "توين_ريبوسيتوري_OLD_واريهاوس": "twine.repository.OLD_WAREHOUSE",
    "توين_ريبوسيتوري_TEST_واريهاوس": "twine.repository.TEST_WAREHOUSE",
    "توين_ريبوسيتوري_ليجاسي_PYPI": "twine.repository.LEGACY_PYPI",
    "توين_ريبوسيتوري_ليجاسي_TEST_PYPI": "twine.repository.LEGACY_TEST_PYPI",
    "توين_ريبوسيتوري_واريهاوس": "twine.repository.WAREHOUSE",
    "توين_ريبوسيتوري_واريهاوس_WEB": "twine.repository.WAREHOUSE_WEB",
    "توين_وتيلس_TEST_ريبوسيتوري": "twine.utils.TEST_REPOSITORY",
    "توين_وتيلس_افتراضي_إعداد_FILE": "twine.utils.DEFAULT_CONFIG_FILE",
    "توين_وتيلس_افتراضي_ريبوسيتوري": "twine.utils.DEFAULT_REPOSITORY",
}

IMPORT_MODULES = ['twine', 'twine.auth', 'twine.cli', 'twine.commands', 'twine.commands.check', 'twine.commands.register', 'twine.commands.upload', 'twine.distribution', 'twine.exceptions', 'twine.package', 'twine.repository', 'twine.sdist', 'twine.settings', 'twine.utils', 'twine.wheel']
IMPORT_CHECK = r"(?<![\w.])(?:twine)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TWINE_HELP = [
    "# twine - نشر الحزم",
]

_TWINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _twine_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TWINE_CONSTS:
        return TWINE_CONSTS[word]
    if word in TWINE_FUNCS:
        return TWINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TWINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TWINE_TOKEN.sub(_twine_replace, text)
