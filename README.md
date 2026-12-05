# مكتبة datalab_python_sdk للغة APL

مكتبة datalab_sdk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `datalab_sdk`.

## التثبيت

```
عمار مكتبة تحميل datalab_python_sdk
```

أو من داخل مشروعك:

```apl
استورد datalab_sdk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `datalab_sdk`، فلازم تكون متسطبة:

```
pip install datalab-python-sdk
```

## الكلمات اللي بتضيفها

**229 عنصراً عربياً** (الدوال: 224، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داتالاب_سدك_اوث_إعداد_مسار` | `datalab_sdk.auth.config_path` | دالة |
| `داتالاب_سدك_اوث_احذف_سافيد_ابي_مفتاح` | `datalab_sdk.auth.delete_saved_api_key` | دالة |
| `داتالاب_سدك_اوث_حمّل_سافيد_ابي_مفتاح` | `datalab_sdk.auth.load_saved_api_key` | دالة |
| `داتالاب_سدك_اوث_ديفيك_لوجين` | `datalab_sdk.auth.device_login` | دالة |
| `داتالاب_سدك_اوث_ريسولف_ابي_مفتاح` | `datalab_sdk.auth.resolve_api_key` | دالة |
| `داتالاب_سدك_اوث_ساف_ابي_مفتاح` | `datalab_sdk.auth.save_api_key` | دالة |
| `داتالاب_سدك_كلي_بارس_يكستينسيونس` | `datalab_sdk.cli.parse_extensions` | دالة |
| `داتالاب_سدك_كلي_بروسيس_دوكومينتس` | `datalab_sdk.cli.process_documents` | دالة |
| `داتالاب_سدك_كلي_بروسيس_فيليس_اسينك` | `datalab_sdk.cli.process_files_async` | دالة |
| `داتالاب_سدك_كلي_جد_فيليس_ين_ديريكتوري` | `datalab_sdk.cli.find_files_in_directory` | دالة |
| `داتالاب_سدك_كلي_جلب_فيليس_إلى_بروسيس` | `datalab_sdk.cli.get_files_to_process` | دالة |
| `داتالاب_سدك_كلي_سيتوب_اوتبوت_ديريكتوري` | `datalab_sdk.cli.setup_output_directory` | دالة |
| `داتالاب_سدك_كلي_شو_ريسولتس` | `datalab_sdk.cli.show_results` | دالة |
| `داتالاب_سدك_كلي_كومون_خيارات` | `datalab_sdk.cli.common_options` | دالة |
| `داتالاب_سدك_كلي_كونفيرت_يكسترا_خيارات` | `datalab_sdk.cli.convert_extra_options` | دالة |
| `داتالاب_سدك_كلي_ماركير_خيارات` | `datalab_sdk.cli.marker_options` | دالة |
| `داتالاب_سدك_كلي_ويبهوك_خيار` | `datalab_sdk.cli.webhook_option` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت` | `datalab_sdk.client.AsyncDatalabClient` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_أغلق` | `datalab_sdk.client.AsyncDatalabClient.close` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_إنشاء_بيبيلين` | `datalab_sdk.client.AsyncDatalabClient.create_pipeline` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_إنشاء_بيبيلين_فيرسيون` | `datalab_sdk.client.AsyncDatalabClient.create_pipeline_version` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_إنشاء_دوكومينت` | `datalab_sdk.client.AsyncDatalabClient.create_document` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_إنشاء_كومباريسون` | `datalab_sdk.client.AsyncDatalabClient.create_comparison` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_إنشاء_يفال` | `datalab_sdk.client.AsyncDatalabClient.create_eval` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_إنشاء_يكستراكتيون_ستشيما` | `datalab_sdk.client.AsyncDatalabClient.create_extraction_schema` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_احذف_ملف` | `datalab_sdk.client.AsyncDatalabClient.delete_file` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_احذف_نتيجة` | `datalab_sdk.client.AsyncDatalabClient.delete_result` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_احذف_يكستراكتيون_ستشيما` | `datalab_sdk.client.AsyncDatalabClient.delete_extraction_schema` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_ارتشيف_بيبيلين` | `datalab_sdk.client.AsyncDatalabClient.archive_pipeline` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_ارتشيف_كوستوم_بروسيسور` | `datalab_sdk.client.AsyncDatalabClient.archive_custom_processor` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_انتظار_فور_كومباريسون` | `datalab_sdk.client.AsyncDatalabClient.wait_for_comparison` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_انتظار_فور_يفال` | `datalab_sdk.client.AsyncDatalabClient.wait_for_eval` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_تجاهل_بيبيلين_درافت` | `datalab_sdk.client.AsyncDatalabClient.discard_pipeline_draft` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_تراك_تشانجيس` | `datalab_sdk.client.AsyncDatalabClient.track_changes` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_تشيك_ستاتوس` | `datalab_sdk.client.AsyncDatalabClient.check_status` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_بيبيلين` | `datalab_sdk.client.AsyncDatalabClient.get_pipeline` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_بيبيلين_معدل` | `datalab_sdk.client.AsyncDatalabClient.get_pipeline_rate` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_بيبيلين_يكسيكوتيون` | `datalab_sdk.client.AsyncDatalabClient.get_pipeline_execution` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_ريداكتيون_بريسيتس` | `datalab_sdk.client.AsyncDatalabClient.get_redaction_presets` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_ستيب_نتيجة` | `datalab_sdk.client.AsyncDatalabClient.get_step_result` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_فورم_بارامس` | `datalab_sdk.client.AsyncDatalabClient.get_form_params` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_كوستوم_بروسيسور_ستاتوس` | `datalab_sdk.client.AsyncDatalabClient.get_custom_processor_status` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_كومباريسون` | `datalab_sdk.client.AsyncDatalabClient.get_comparison` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_كومباريسون_ديفيرينسيس` | `datalab_sdk.client.AsyncDatalabClient.get_comparison_differences` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_ملف_دونلود_ورل` | `datalab_sdk.client.AsyncDatalabClient.get_file_download_url` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_ملف_ميتاداتا` | `datalab_sdk.client.AsyncDatalabClient.get_file_metadata` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_نتيجة` | `datalab_sdk.client.AsyncDatalabClient.get_result` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_يفال` | `datalab_sdk.client.AsyncDatalabClient.get_eval` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_يفال_ديفيرينسيس` | `datalab_sdk.client.AsyncDatalabClient.get_eval_differences` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_يكستراكتيون_ستشيما` | `datalab_sdk.client.AsyncDatalabClient.get_extraction_schema` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جينيرات_يكستراكتيون_ستشيماس` | `datalab_sdk.client.AsyncDatalabClient.generate_extraction_schemas` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_حدّث_بيبيلين` | `datalab_sdk.client.AsyncDatalabClient.update_pipeline` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_حدّث_يكستراكتيون_ستشيما` | `datalab_sdk.client.AsyncDatalabClient.update_extraction_schema` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_ريداكت` | `datalab_sdk.client.AsyncDatalabClient.redact` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_ساف_بيبيلين` | `datalab_sdk.client.AsyncDatalabClient.save_pipeline` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_سوبميت_إنشاء_دوكومينت` | `datalab_sdk.client.AsyncDatalabClient.submit_create_document` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_سوبميت_اجينت` | `datalab_sdk.client.AsyncDatalabClient.submit_agent` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_سوبميت_تراك_تشانجيس` | `datalab_sdk.client.AsyncDatalabClient.submit_track_changes` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_سوبميت_ريداكت` | `datalab_sdk.client.AsyncDatalabClient.submit_redact` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_سوبميت_سيجمينت` | `datalab_sdk.client.AsyncDatalabClient.submit_segment` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_سوبميت_فورم_فيلدس` | `datalab_sdk.client.AsyncDatalabClient.submit_form_fields` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_سوبميت_فيل` | `datalab_sdk.client.AsyncDatalabClient.submit_fill` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_سوبميت_كونفيرت` | `datalab_sdk.client.AsyncDatalabClient.submit_convert` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_سوبميت_يكستراكت` | `datalab_sdk.client.AsyncDatalabClient.submit_extract` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_سيجمينت` | `datalab_sdk.client.AsyncDatalabClient.segment` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_شغّل_اجينت` | `datalab_sdk.client.AsyncDatalabClient.run_agent` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_شغّل_بيبيلين` | `datalab_sdk.client.AsyncDatalabClient.run_pipeline` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_شغّل_كوستوم_بروسيسور` | `datalab_sdk.client.AsyncDatalabClient.run_custom_processor` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_شغّل_كوستوم_بيبيلين` | `datalab_sdk.client.AsyncDatalabClient.run_custom_pipeline` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_ضبط_اكتيف_بروسيسور_فيرسيون` | `datalab_sdk.client.AsyncDatalabClient.set_active_processor_version` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_فورم_فيلدس` | `datalab_sdk.client.AsyncDatalabClient.form_fields` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_فيل` | `datalab_sdk.client.AsyncDatalabClient.fill` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_قائمة_بيبيلين_فيرسيونس` | `datalab_sdk.client.AsyncDatalabClient.list_pipeline_versions` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_قائمة_بيبيلين_يكسيكوتيونس` | `datalab_sdk.client.AsyncDatalabClient.list_pipeline_executions` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_قائمة_بيبيلينيس` | `datalab_sdk.client.AsyncDatalabClient.list_pipelines` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_قائمة_فيليس` | `datalab_sdk.client.AsyncDatalabClient.list_files` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_قائمة_كوستوم_بروسيسور_فيرسيونس` | `datalab_sdk.client.AsyncDatalabClient.list_custom_processor_versions` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_قائمة_كوستوم_بروسيسورس` | `datalab_sdk.client.AsyncDatalabClient.list_custom_processors` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_قائمة_كومباريسونس` | `datalab_sdk.client.AsyncDatalabClient.list_comparisons` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_قائمة_يفالس` | `datalab_sdk.client.AsyncDatalabClient.list_evals` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_قائمة_يكستراكتيون_ستشيماس` | `datalab_sdk.client.AsyncDatalabClient.list_extraction_schemas` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_كونفيرت` | `datalab_sdk.client.AsyncDatalabClient.convert` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_وبلود_فيليس` | `datalab_sdk.client.AsyncDatalabClient.upload_files` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_وكر` | `datalab_sdk.client.AsyncDatalabClient.ocr` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_ونارتشيف_بيبيلين` | `datalab_sdk.client.AsyncDatalabClient.unarchive_pipeline` | دالة |
| `داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_يكستراكت` | `datalab_sdk.client.AsyncDatalabClient.extract` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت` | `datalab_sdk.client.DatalabClient` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_إنشاء_بيبيلين` | `datalab_sdk.client.DatalabClient.create_pipeline` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_إنشاء_بيبيلين_فيرسيون` | `datalab_sdk.client.DatalabClient.create_pipeline_version` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_إنشاء_دوكومينت` | `datalab_sdk.client.DatalabClient.create_document` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_إنشاء_كومباريسون` | `datalab_sdk.client.DatalabClient.create_comparison` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_إنشاء_يفال` | `datalab_sdk.client.DatalabClient.create_eval` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_إنشاء_يكستراكتيون_ستشيما` | `datalab_sdk.client.DatalabClient.create_extraction_schema` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_احذف_ملف` | `datalab_sdk.client.DatalabClient.delete_file` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_احذف_نتيجة` | `datalab_sdk.client.DatalabClient.delete_result` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_احذف_يكستراكتيون_ستشيما` | `datalab_sdk.client.DatalabClient.delete_extraction_schema` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_ارتشيف_بيبيلين` | `datalab_sdk.client.DatalabClient.archive_pipeline` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_ارتشيف_كوستوم_بروسيسور` | `datalab_sdk.client.DatalabClient.archive_custom_processor` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_انتظار_فور_كومباريسون` | `datalab_sdk.client.DatalabClient.wait_for_comparison` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_انتظار_فور_يفال` | `datalab_sdk.client.DatalabClient.wait_for_eval` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_تجاهل_بيبيلين_درافت` | `datalab_sdk.client.DatalabClient.discard_pipeline_draft` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_تراك_تشانجيس` | `datalab_sdk.client.DatalabClient.track_changes` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_تشيك_ستاتوس` | `datalab_sdk.client.DatalabClient.check_status` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_بيبيلين` | `datalab_sdk.client.DatalabClient.get_pipeline` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_بيبيلين_معدل` | `datalab_sdk.client.DatalabClient.get_pipeline_rate` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_بيبيلين_يكسيكوتيون` | `datalab_sdk.client.DatalabClient.get_pipeline_execution` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_ريداكتيون_بريسيتس` | `datalab_sdk.client.DatalabClient.get_redaction_presets` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_ستيب_نتيجة` | `datalab_sdk.client.DatalabClient.get_step_result` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_كوستوم_بروسيسور_ستاتوس` | `datalab_sdk.client.DatalabClient.get_custom_processor_status` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_كومباريسون` | `datalab_sdk.client.DatalabClient.get_comparison` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_كومباريسون_ديفيرينسيس` | `datalab_sdk.client.DatalabClient.get_comparison_differences` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_ملف_دونلود_ورل` | `datalab_sdk.client.DatalabClient.get_file_download_url` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_ملف_ميتاداتا` | `datalab_sdk.client.DatalabClient.get_file_metadata` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_نتيجة` | `datalab_sdk.client.DatalabClient.get_result` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_يفال` | `datalab_sdk.client.DatalabClient.get_eval` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_يفال_ديفيرينسيس` | `datalab_sdk.client.DatalabClient.get_eval_differences` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_يكستراكتيون_ستشيما` | `datalab_sdk.client.DatalabClient.get_extraction_schema` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_جينيرات_يكستراكتيون_ستشيماس` | `datalab_sdk.client.DatalabClient.generate_extraction_schemas` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_حدّث_بيبيلين` | `datalab_sdk.client.DatalabClient.update_pipeline` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_حدّث_يكستراكتيون_ستشيما` | `datalab_sdk.client.DatalabClient.update_extraction_schema` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_ريداكت` | `datalab_sdk.client.DatalabClient.redact` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_ساف_بيبيلين` | `datalab_sdk.client.DatalabClient.save_pipeline` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_سوبميت_إنشاء_دوكومينت` | `datalab_sdk.client.DatalabClient.submit_create_document` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_سوبميت_اجينت` | `datalab_sdk.client.DatalabClient.submit_agent` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_سوبميت_تراك_تشانجيس` | `datalab_sdk.client.DatalabClient.submit_track_changes` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_سوبميت_ريداكت` | `datalab_sdk.client.DatalabClient.submit_redact` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_سوبميت_سيجمينت` | `datalab_sdk.client.DatalabClient.submit_segment` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_سوبميت_فورم_فيلدس` | `datalab_sdk.client.DatalabClient.submit_form_fields` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_سوبميت_فيل` | `datalab_sdk.client.DatalabClient.submit_fill` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_سوبميت_كونفيرت` | `datalab_sdk.client.DatalabClient.submit_convert` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_سوبميت_يكستراكت` | `datalab_sdk.client.DatalabClient.submit_extract` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_سيجمينت` | `datalab_sdk.client.DatalabClient.segment` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_شغّل_اجينت` | `datalab_sdk.client.DatalabClient.run_agent` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_شغّل_بيبيلين` | `datalab_sdk.client.DatalabClient.run_pipeline` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_شغّل_كوستوم_بروسيسور` | `datalab_sdk.client.DatalabClient.run_custom_processor` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_شغّل_كوستوم_بيبيلين` | `datalab_sdk.client.DatalabClient.run_custom_pipeline` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_ضبط_اكتيف_بروسيسور_فيرسيون` | `datalab_sdk.client.DatalabClient.set_active_processor_version` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_فورم_فيلدس` | `datalab_sdk.client.DatalabClient.form_fields` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_فيل` | `datalab_sdk.client.DatalabClient.fill` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_قائمة_بيبيلين_فيرسيونس` | `datalab_sdk.client.DatalabClient.list_pipeline_versions` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_قائمة_بيبيلين_يكسيكوتيونس` | `datalab_sdk.client.DatalabClient.list_pipeline_executions` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_قائمة_بيبيلينيس` | `datalab_sdk.client.DatalabClient.list_pipelines` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_قائمة_فيليس` | `datalab_sdk.client.DatalabClient.list_files` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_قائمة_كوستوم_بروسيسور_فيرسيونس` | `datalab_sdk.client.DatalabClient.list_custom_processor_versions` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_قائمة_كوستوم_بروسيسورس` | `datalab_sdk.client.DatalabClient.list_custom_processors` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_قائمة_كومباريسونس` | `datalab_sdk.client.DatalabClient.list_comparisons` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_قائمة_يفالس` | `datalab_sdk.client.DatalabClient.list_evals` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_قائمة_يكستراكتيون_ستشيماس` | `datalab_sdk.client.DatalabClient.list_extraction_schemas` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_كونفيرت` | `datalab_sdk.client.DatalabClient.convert` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_وبلود_فيليس` | `datalab_sdk.client.DatalabClient.upload_files` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_وكر` | `datalab_sdk.client.DatalabClient.ocr` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_ونارتشيف_بيبيلين` | `datalab_sdk.client.DatalabClient.unarchive_pipeline` | دالة |
| `داتالاب_سدك_كلينت_داتالاب_كلينت_يكستراكت` | `datalab_sdk.client.DatalabClient.extract` | دالة |
| `داتالاب_سدك_موديلس_OCR_خيارات` | `datalab_sdk.models.OCROptions` | دالة |
| `داتالاب_سدك_موديلس_OCR_نتيجة` | `datalab_sdk.models.OCRResult` | دالة |
| `داتالاب_سدك_موديلس_OCR_نتيجة_جلب_نص` | `datalab_sdk.models.OCRResult.get_text` | دالة |
| `داتالاب_سدك_موديلس_OCR_نتيجة_ساف_اوتبوت` | `datalab_sdk.models.OCRResult.save_output` | دالة |
| `داتالاب_سدك_موديلس_إنشاء_دوكومينت_نتيجة` | `datalab_sdk.models.CreateDocumentResult` | دالة |
| `داتالاب_سدك_موديلس_إنشاء_دوكومينت_نتيجة_ساف_اوتبوت` | `datalab_sdk.models.CreateDocumentResult.save_output` | دالة |
| `داتالاب_سدك_موديلس_اجينت_خيارات` | `datalab_sdk.models.AgentOptions` | دالة |
| `داتالاب_سدك_موديلس_اجينت_خيارات_إلى_فورم_بيانات` | `datalab_sdk.models.AgentOptions.to_form_data` | دالة |
| `داتالاب_سدك_موديلس_اجينت_نتيجة` | `datalab_sdk.models.AgentResult` | دالة |
| `داتالاب_سدك_موديلس_اجينت_نتيجة_ساف_اوتبوت` | `datalab_sdk.models.AgentResult.save_output` | دالة |
| `داتالاب_سدك_موديلس_بروسيسينج_خيارات` | `datalab_sdk.models.ProcessingOptions` | دالة |
| `داتالاب_سدك_موديلس_بروسيسينج_خيارات_إلى_فورم_بيانات` | `datalab_sdk.models.ProcessingOptions.to_form_data` | دالة |
| `داتالاب_سدك_موديلس_بيبيلين_إعداد` | `datalab_sdk.models.PipelineConfig` | دالة |
| `داتالاب_سدك_موديلس_بيبيلين_بروسيسور` | `datalab_sdk.models.PipelineProcessor` | دالة |
| `داتالاب_سدك_موديلس_بيبيلين_بروسيسور_إلى_قاموس` | `datalab_sdk.models.PipelineProcessor.to_dict` | دالة |
| `داتالاب_سدك_موديلس_بيبيلين_فيرسيون` | `datalab_sdk.models.PipelineVersion` | دالة |
| `داتالاب_سدك_موديلس_بيبيلين_يكسيكوتيون` | `datalab_sdk.models.PipelineExecution` | دالة |
| `داتالاب_سدك_موديلس_بيبيلين_يكسيكوتيون_ستيب_نتيجة` | `datalab_sdk.models.PipelineExecutionStepResult` | دالة |
| `داتالاب_سدك_موديلس_تراك_تشانجيس_خيارات` | `datalab_sdk.models.TrackChangesOptions` | دالة |
| `داتالاب_سدك_موديلس_ريداكت_خيارات` | `datalab_sdk.models.RedactOptions` | دالة |
| `داتالاب_سدك_موديلس_ريداكت_خيارات_إلى_فورم_بيانات` | `datalab_sdk.models.RedactOptions.to_form_data` | دالة |
| `داتالاب_سدك_موديلس_ريداكت_نتيجة` | `datalab_sdk.models.RedactResult` | دالة |
| `داتالاب_سدك_موديلس_ريداكت_نتيجة_ساف_اوتبوت` | `datalab_sdk.models.RedactResult.save_output` | دالة |
| `داتالاب_سدك_موديلس_ريكويست_ستاتوس` | `datalab_sdk.models.RequestStatus` | دالة |
| `داتالاب_سدك_موديلس_سوبميتيد_ريكويست` | `datalab_sdk.models.SubmittedRequest` | دالة |
| `داتالاب_سدك_موديلس_سيجمينت_خيارات` | `datalab_sdk.models.SegmentOptions` | دالة |
| `داتالاب_سدك_موديلس_فورم_فيلدس_خيارات` | `datalab_sdk.models.FormFieldsOptions` | دالة |
| `داتالاب_سدك_موديلس_فورم_فيلدس_نتيجة` | `datalab_sdk.models.FormFieldsResult` | دالة |
| `داتالاب_سدك_موديلس_فورم_فيلدس_نتيجة_ساف_اوتبوت` | `datalab_sdk.models.FormFieldsResult.save_output` | دالة |
| `داتالاب_سدك_موديلس_فورم_فيلينج_خيارات` | `datalab_sdk.models.FormFillingOptions` | دالة |
| `داتالاب_سدك_موديلس_فورم_فيلينج_خيارات_إلى_فورم_بيانات` | `datalab_sdk.models.FormFillingOptions.to_form_data` | دالة |
| `داتالاب_سدك_موديلس_فورم_فيلينج_نتيجة` | `datalab_sdk.models.FormFillingResult` | دالة |
| `داتالاب_سدك_موديلس_فورم_فيلينج_نتيجة_ساف_اوتبوت` | `datalab_sdk.models.FormFillingResult.save_output` | دالة |
| `داتالاب_سدك_موديلس_كوستوم_بروسيسور` | `datalab_sdk.models.CustomProcessor` | دالة |
| `داتالاب_سدك_موديلس_كوستوم_بروسيسور_خيارات` | `datalab_sdk.models.CustomProcessorOptions` | دالة |
| `داتالاب_سدك_موديلس_كوستوم_بروسيسور_فيرسيون` | `datalab_sdk.models.CustomProcessorVersion` | دالة |
| `داتالاب_سدك_موديلس_كومباريسون` | `datalab_sdk.models.Comparison` | دالة |
| `داتالاب_سدك_موديلس_كومباريسون_دوكومينت_نتيجة` | `datalab_sdk.models.ComparisonDocumentResult` | دالة |
| `داتالاب_سدك_موديلس_كومباريسون_ديفيرينسيس` | `datalab_sdk.models.ComparisonDifferences` | دالة |
| `داتالاب_سدك_موديلس_كومباريسون_فاريانت` | `datalab_sdk.models.ComparisonVariant` | دالة |
| `داتالاب_سدك_موديلس_كومباريسون_فاريانت_إلى_قاموس` | `datalab_sdk.models.ComparisonVariant.to_dict` | دالة |
| `داتالاب_سدك_موديلس_كومباريسون_فاريانت_نتيجة` | `datalab_sdk.models.ComparisonVariantResult` | دالة |
| `داتالاب_سدك_موديلس_كومباريسون_فرق` | `datalab_sdk.models.ComparisonDifference` | دالة |
| `داتالاب_سدك_موديلس_كومباريسون_فيلد` | `datalab_sdk.models.ComparisonField` | دالة |
| `داتالاب_سدك_موديلس_كومباريسون_قائمة` | `datalab_sdk.models.ComparisonList` | دالة |
| `داتالاب_سدك_موديلس_كومباريسون_ملف` | `datalab_sdk.models.ComparisonFile` | دالة |
| `داتالاب_سدك_موديلس_كونفيرت_خيارات` | `datalab_sdk.models.ConvertOptions` | دالة |
| `داتالاب_سدك_موديلس_كونفيرت_خيارات_إلى_فورم_بيانات` | `datalab_sdk.models.ConvertOptions.to_form_data` | دالة |
| `داتالاب_سدك_موديلس_كونفيرسيون_نتيجة` | `datalab_sdk.models.ConversionResult` | دالة |
| `داتالاب_سدك_موديلس_كونفيرسيون_نتيجة_ساف_اوتبوت` | `datalab_sdk.models.ConversionResult.save_output` | دالة |
| `داتالاب_سدك_موديلس_ملف_نتيجة` | `datalab_sdk.models.FileResult` | دالة |
| `داتالاب_سدك_موديلس_وبلوديد_ملف_ميتاداتا` | `datalab_sdk.models.UploadedFileMetadata` | دالة |
| `داتالاب_سدك_موديلس_يكستراكت_خيارات` | `datalab_sdk.models.ExtractOptions` | دالة |
| `داتالاب_سدك_موديلس_يكستراكت_خيارات_إلى_فورم_بيانات` | `datalab_sdk.models.ExtractOptions.to_form_data` | دالة |
| `داتالاب_سدك_موديلس_يكستراكتيون_ستشيما` | `datalab_sdk.models.ExtractionSchema` | دالة |
| `داتالاب_سدك_موديلس_يكستراكتيون_ستشيما_سوجيستيونس` | `datalab_sdk.models.ExtractionSchemaSuggestions` | دالة |
| `داتالاب_سدك_يكسيبتيونس_ابي_خطأ_فور_ستاتوس` | `datalab_sdk.exceptions.api_error_for_status` | دالة |
| `داتالاب_سدك_يكسيبتيونس_داتالاب_API_خطأ` | `datalab_sdk.exceptions.DatalabAPIError` | دالة |
| `داتالاب_سدك_يكسيبتيونس_داتالاب_اوثينتيكاتيون_خطأ` | `datalab_sdk.exceptions.DatalabAuthenticationError` | دالة |
| `داتالاب_سدك_يكسيبتيونس_داتالاب_بروسيسينج_خطأ` | `datalab_sdk.exceptions.DatalabProcessingError` | دالة |
| `داتالاب_سدك_يكسيبتيونس_داتالاب_بولينج_مهلة_خطأ` | `datalab_sdk.exceptions.DatalabPollingTimeoutError` | دالة |
| `داتالاب_سدك_يكسيبتيونس_داتالاب_بيمينت_ريكويريد_خطأ` | `datalab_sdk.exceptions.DatalabPaymentRequiredError` | دالة |
| `داتالاب_سدك_يكسيبتيونس_داتالاب_ترانسفير_مهلة_خطأ` | `datalab_sdk.exceptions.DatalabTransferTimeoutError` | دالة |
| `داتالاب_سدك_يكسيبتيونس_داتالاب_خطأ` | `datalab_sdk.exceptions.DatalabError` | دالة |
| `داتالاب_سدك_يكسيبتيونس_داتالاب_ريسبونس_خطأ` | `datalab_sdk.exceptions.DatalabResponseError` | دالة |
| `داتالاب_سدك_يكسيبتيونس_داتالاب_سيرفير_خطأ` | `datalab_sdk.exceptions.DatalabServerError` | دالة |
| `داتالاب_سدك_يكسيبتيونس_داتالاب_فاليداتيون_خطأ` | `datalab_sdk.exceptions.DatalabValidationError` | دالة |
| `داتالاب_سدك_يكسيبتيونس_داتالاب_معدل_حد_خطأ` | `datalab_sdk.exceptions.DatalabRateLimitError` | دالة |
| `داتالاب_سدك_يكسيبتيونس_داتالاب_ملف_خطأ` | `datalab_sdk.exceptions.DatalabFileError` | دالة |
| `داتالاب_سدك_يكسيبتيونس_داتالاب_مهلة_خطأ` | `datalab_sdk.exceptions.DatalabTimeoutError` | دالة |
| `داتالاب_سدك_يكسيبتيونس_داتالاب_نوت_فاوند_خطأ` | `datalab_sdk.exceptions.DatalabNotFoundError` | دالة |
| `داتالاب_سدك_اوث_KEYS_PAGE` | `datalab_sdk.auth.KEYS_PAGE` | ثابت |
| `داتالاب_سدك_كلي_افتراضي_اوتبوت_DIR` | `datalab_sdk.cli.DEFAULT_OUTPUT_DIR` | ثابت |
| `داتالاب_سدك_كلي_اوتبوت_ماركير` | `datalab_sdk.cli.OUTPUT_MARKER` | ثابت |
| `داتالاب_سدك_كلينت_FAST_POLL_ثوانٍ` | `datalab_sdk.client.FAST_POLL_SECONDS` | ثابت |
| `داتالاب_سدك_كلينت_FAST_POLL_ينتيرفال` | `datalab_sdk.client.FAST_POLL_INTERVAL` | ثابت |
