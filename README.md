# مكتبة twine للغة APL

نشر الحزم. كلمات عربية للغة APL تلف حزمة Python الحقيقية `twine`.

## التثبيت

```
عمار مكتبة تحميل twine
```

أو من داخل مشروعك:

```apl
استورد twine
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `twine`، فلازم تكون متسطبة:

```
pip install twine
```

## الكلمات اللي بتضيفها

**101 عنصراً عربياً** (الدوال: 91، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `توين_اوث_بريفات` | `twine.auth.Private` | دالة |
| `توين_اوث_بريفات_برومبت` | `twine.auth.Private.prompt` | دالة |
| `توين_اوث_تروستيد_بوبليشينج_اوثينتيكاتور` | `twine.auth.TrustedPublishingAuthenticator` | دالة |
| `توين_اوث_تروستيد_بوبليشينج_توكين` | `twine.auth.TrustedPublishingToken` | دالة |
| `توين_اوث_تروستيد_بوبليشينج_توكين_ريتريفال_خطأ` | `twine.auth.TrustedPublishingTokenRetrievalError` | دالة |
| `توين_اوث_ريسولفير` | `twine.auth.Resolver` | دالة |
| `توين_اوث_ريسولفير_باسورد_فروم_كيرينج_ور_تروستيد_بوبليشينج_ور_برومبت` | `twine.auth.Resolver.password_from_keyring_or_trusted_publishing_or_prompt` | دالة |
| `توين_اوث_ريسولفير_برومبت` | `twine.auth.Resolver.prompt` | دالة |
| `توين_اوث_ريسولفير_تشوس` | `twine.auth.Resolver.choose` | دالة |
| `توين_اوث_ريسولفير_جلب_باسورد_فروم_كيرينج` | `twine.auth.Resolver.get_password_from_keyring` | دالة |
| `توين_اوث_ريسولفير_جلب_وسيرنام_فروم_كيرينج` | `twine.auth.Resolver.get_username_from_keyring` | دالة |
| `توين_اوث_ريسولفير_ماك_تروستيد_بوبليشينج_توكين` | `twine.auth.Resolver.make_trusted_publishing_token` | دالة |
| `توين_اوث_ريسولفير_هل_بيبي` | `twine.auth.Resolver.is_pypi` | دالة |
| `توين_اوث_ريسولفير_وسيرنام_فروم_كيرينج_ور_برومبت` | `twine.auth.Resolver.username_from_keyring_or_prompt` | دالة |
| `توين_اوث_كريدينتيال_ينبوت` | `twine.auth.CredentialInput` | دالة |
| `توين_باكاج_باكاج_ملف` | `twine.package.PackageFile` | دالة |
| `توين_باكاج_باكاج_ملف_أضف_اتيستاتيونس` | `twine.package.PackageFile.add_attestations` | دالة |
| `توين_باكاج_باكاج_ملف_أضف_جبج_سيجناتور` | `twine.package.PackageFile.add_gpg_signature` | دالة |
| `توين_باكاج_باكاج_ملف_سيجن` | `twine.package.PackageFile.sign` | دالة |
| `توين_باكاج_باكاج_ملف_شغّل_جبج` | `twine.package.PackageFile.run_gpg` | دالة |
| `توين_باكاج_باكاج_ملف_فروم_فيلينام` | `twine.package.PackageFile.from_filename` | دالة |
| `توين_باكاج_باكاج_ملف_ميتاداتا_ديكتيوناري` | `twine.package.PackageFile.metadata_dictionary` | دالة |
| `توين_باكاج_باكاج_ميتاداتا` | `twine.package.PackageMetadata` | دالة |
| `توين_باكاج_هاش_ماناجير` | `twine.package.HashManager` | دالة |
| `توين_باكاج_هاش_ماناجير_هاش` | `twine.package.HashManager.hash` | دالة |
| `توين_باكاج_هاش_ماناجير_هيكسديجيست` | `twine.package.HashManager.hexdigest` | دالة |
| `توين_باكاج_هيكسديجيست` | `twine.package.Hexdigest` | دالة |
| `توين_ديستريبوتيون_ديستريبوتيون` | `twine.distribution.Distribution` | دالة |
| `توين_ديستريبوتيون_ديستريبوتيون_اقرأ` | `twine.distribution.Distribution.read` | دالة |
| `توين_ريبوسيتوري_ريبوسيتوري` | `twine.repository.Repository` | دالة |
| `توين_ريبوسيتوري_ريبوسيتوري_أغلق` | `twine.repository.Repository.close` | دالة |
| `توين_ريبوسيتوري_ريبوسيتوري_باكاج_هل_وبلوديد` | `twine.repository.Repository.package_is_uploaded` | دالة |
| `توين_ريبوسيتوري_ريبوسيتوري_ريجيستير` | `twine.repository.Repository.register` | دالة |
| `توين_ريبوسيتوري_ريبوسيتوري_ريليس_ورلس` | `twine.repository.Repository.release_urls` | دالة |
| `توين_ريبوسيتوري_ريبوسيتوري_ضبط_سيرتيفيكات_اوثوريتي` | `twine.repository.Repository.set_certificate_authority` | دالة |
| `توين_ريبوسيتوري_ريبوسيتوري_ضبط_كلينت_سيرتيفيكات` | `twine.repository.Repository.set_client_certificate` | دالة |
| `توين_ريبوسيتوري_ريبوسيتوري_فيريفي_باكاج_ينتيجريتي` | `twine.repository.Repository.verify_package_integrity` | دالة |
| `توين_ريبوسيتوري_ريبوسيتوري_وبلود` | `twine.repository.Repository.upload` | دالة |
| `توين_سديست_S_ديست` | `twine.sdist.SDist` | دالة |
| `توين_سديست_اضمم_S_ديست` | `twine.sdist.ZipSDist` | دالة |
| `توين_سديست_اضمم_S_ديست_اقرأ` | `twine.sdist.ZipSDist.read` | دالة |
| `توين_سديست_تار_جز_S_ديست` | `twine.sdist.TarGzSDist` | دالة |
| `توين_سديست_تار_جز_S_ديست_اقرأ` | `twine.sdist.TarGzSDist.read` | دالة |
| `توين_سيتينجس_سيتينجس` | `twine.settings.Settings` | دالة |
| `توين_سيتينجس_سيتينجس_إنشاء_ريبوسيتوري` | `twine.settings.Settings.create_repository` | دالة |
| `توين_سيتينجس_سيتينجس_تشيك_ريبوسيتوري_ورل` | `twine.settings.Settings.check_repository_url` | دالة |
| `توين_سيتينجس_سيتينجس_ريجيستير_ارجبارس_ارجومينتس` | `twine.settings.Settings.register_argparse_arguments` | دالة |
| `توين_سيتينجس_سيتينجس_فروم_ارجبارس` | `twine.settings.Settings.from_argparse` | دالة |
| `توين_سيتينجس_سيتينجس_فيريفي_فيتور_كابابيليتي` | `twine.settings.Settings.verify_feature_capability` | دالة |
| `توين_كلي_ديب_فيرسيونس` | `twine.cli.dep_versions` | دالة |
| `توين_كلي_ديسباتش` | `twine.cli.dispatch` | دالة |
| `توين_كلي_قائمة_ديبيندينسيس_اند_فيرسيونس` | `twine.cli.list_dependencies_and_versions` | دالة |
| `توين_كلي_كونفيجور_اوتبوت` | `twine.cli.configure_output` | دالة |
| `توين_كوماندس_تشيك_تشيك` | `twine.commands.check.check` | دالة |
| `توين_كوماندس_تشيك_مين` | `twine.commands.check.main` | دالة |
| `توين_كوماندس_ريجيستير_ريجيستير` | `twine.commands.register.register` | دالة |
| `توين_كوماندس_ريجيستير_مين` | `twine.commands.register.main` | دالة |
| `توين_كوماندس_وبلود_سكيب_وبلود` | `twine.commands.upload.skip_upload` | دالة |
| `توين_كوماندس_وبلود_مين` | `twine.commands.upload.main` | دالة |
| `توين_كوماندس_وبلود_وبلود` | `twine.commands.upload.upload` | دالة |
| `توين_كوماندس_ينبوتس` | `twine.commands.Inputs` | دالة |
| `توين_وتيلس_تشيك_ستاتوس_كود` | `twine.utils.check_status_code` | دالة |
| `توين_وتيلس_جلب_إعداد` | `twine.utils.get_config` | دالة |
| `توين_وتيلس_جلب_ريبوسيتوري_فروم_إعداد` | `twine.utils.get_repository_from_config` | دالة |
| `توين_وتيلس_جلب_ملف_حجم` | `twine.utils.get_file_size` | دالة |
| `توين_وتيلس_جلب_وسيرباس_قيمة` | `twine.utils.get_userpass_value` | دالة |
| `توين_وتيلس_سانيتيز_ورل` | `twine.utils.sanitize_url` | دالة |
| `توين_وتيلس_ماك_ريكويستس_سيسيون` | `twine.utils.make_requests_session` | دالة |
| `توين_وتيلس_نورماليز_ريبوسيتوري_ورل` | `twine.utils.normalize_repository_url` | دالة |
| `توين_وتيلس_ينفيرونمينت_افتراضي` | `twine.utils.EnvironmentDefault` | دالة |
| `توين_وتيلس_ينفيرونمينت_علم` | `twine.utils.EnvironmentFlag` | دالة |
| `توين_وتيلس_ينفيرونمينت_علم_منطقي_فروم_ينف` | `twine.utils.EnvironmentFlag.bool_from_env` | دالة |
| `توين_وهيل_وهيل` | `twine.wheel.Wheel` | دالة |
| `توين_وهيل_وهيل_اقرأ` | `twine.wheel.Wheel.read` | دالة |
| `توين_وهيل_وهيل_جد_كانديدات_ميتاداتا_فيليس` | `twine.wheel.Wheel.find_candidate_metadata_files` | دالة |
| `توين_يكسيبتيونس_باكاج_نوت_فاوند` | `twine.exceptions.PackageNotFound` | دالة |
| `توين_يكسيبتيونس_تروستيد_بوبليشينج_فيلور` | `twine.exceptions.TrustedPublishingFailure` | دالة |
| `توين_يكسيبتيونس_توين_استثناء` | `twine.exceptions.TwineException` | دالة |
| `توين_يكسيبتيونس_ريديريكت_ديتيكتيد` | `twine.exceptions.RedirectDetected` | دالة |
| `توين_يكسيبتيونس_ريديريكت_ديتيكتيد_فروم_ارجس` | `twine.exceptions.RedirectDetected.from_args` | دالة |
| `توين_يكسيبتيونس_نون_ينتيراكتيف` | `twine.exceptions.NonInteractive` | دالة |
| `توين_يكسيبتيونس_وبلود_إلى_ديبريكاتيد_بي_PI_ديتيكتيد` | `twine.exceptions.UploadToDeprecatedPyPIDetected` | دالة |
| `توين_يكسيبتيونس_وبلود_إلى_ديبريكاتيد_بي_PI_ديتيكتيد_فروم_ارجس` | `twine.exceptions.UploadToDeprecatedPyPIDetected.from_args` | دالة |
| `توين_يكسيبتيونس_ونابل_إلى_اقرأ_كونفيجوراتيون_ملف` | `twine.exceptions.UnableToReadConfigurationFile` | دالة |
| `توين_يكسيبتيونس_ونريتشابل_ريبوسيتوري_URL_ديتيكتيد` | `twine.exceptions.UnreachableRepositoryURLDetected` | دالة |
| `توين_يكسيبتيونس_ونسوبورتيد_كونفيجوراتيون` | `twine.exceptions.UnsupportedConfiguration` | دالة |
| `توين_يكسيبتيونس_ينفاليد_بي_PI_وبلود_URL` | `twine.exceptions.InvalidPyPIUploadURL` | دالة |
| `توين_يكسيبتيونس_ينفاليد_ديستريبوتيون` | `twine.exceptions.InvalidDistribution` | دالة |
| `توين_يكسيبتيونس_ينفاليد_سيجنينج_كونفيجوراتيون` | `twine.exceptions.InvalidSigningConfiguration` | دالة |
| `توين_يكسيبتيونس_ينفاليد_سيجنينج_يكسيكوتابل` | `twine.exceptions.InvalidSigningExecutable` | دالة |
| `توين_يكسيبتيونس_ينفاليد_كونفيجوراتيون` | `twine.exceptions.InvalidConfiguration` | دالة |
| `توين_اوث_TOKEN_وسيرنام` | `twine.auth.TOKEN_USERNAME` | ثابت |
| `توين_ريبوسيتوري_OLD_واريهاوس` | `twine.repository.OLD_WAREHOUSE` | ثابت |
| `توين_ريبوسيتوري_TEST_واريهاوس` | `twine.repository.TEST_WAREHOUSE` | ثابت |
| `توين_ريبوسيتوري_ليجاسي_PYPI` | `twine.repository.LEGACY_PYPI` | ثابت |
| `توين_ريبوسيتوري_ليجاسي_TEST_PYPI` | `twine.repository.LEGACY_TEST_PYPI` | ثابت |
| `توين_ريبوسيتوري_واريهاوس` | `twine.repository.WAREHOUSE` | ثابت |
| `توين_ريبوسيتوري_واريهاوس_WEB` | `twine.repository.WAREHOUSE_WEB` | ثابت |
| `توين_وتيلس_TEST_ريبوسيتوري` | `twine.utils.TEST_REPOSITORY` | ثابت |
| `توين_وتيلس_افتراضي_إعداد_FILE` | `twine.utils.DEFAULT_CONFIG_FILE` | ثابت |
| `توين_وتيلس_افتراضي_ريبوسيتوري` | `twine.utils.DEFAULT_REPOSITORY` | ثابت |
