"""مولّد تلقائياً — مكتبة datalab_python_sdk لـ APL.

مكتبة datalab_python_sdk — مكتبة datalab_sdk للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datalab_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATALAB_PYTHON_SDK_FUNCS = {
    "داتالاب_سدك_كلي_بارس_يكستينسيونس": "datalab_sdk.cli.parse_extensions",
    "داتالاب_سدك_كلي_بروسيس_دوكومينتس": "datalab_sdk.cli.process_documents",
    "داتالاب_سدك_كلي_بروسيس_فيليس_اسينك": "datalab_sdk.cli.process_files_async",
    "داتالاب_سدك_كلي_جد_فيليس_ين_ديريكتوري": "datalab_sdk.cli.find_files_in_directory",
    "داتالاب_سدك_كلي_جلب_فيليس_إلى_بروسيس": "datalab_sdk.cli.get_files_to_process",
    "داتالاب_سدك_كلي_سيتوب_اوتبوت_ديريكتوري": "datalab_sdk.cli.setup_output_directory",
    "داتالاب_سدك_كلي_شو_ريسولتس": "datalab_sdk.cli.show_results",
    "داتالاب_سدك_كلي_كومون_خيارات": "datalab_sdk.cli.common_options",
    "داتالاب_سدك_كلي_ماركير_خيارات": "datalab_sdk.cli.marker_options",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت": "datalab_sdk.client.AsyncDatalabClient",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_أغلق": "datalab_sdk.client.AsyncDatalabClient.close",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_إنشاء_بيبيلين": "datalab_sdk.client.AsyncDatalabClient.create_pipeline",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_إنشاء_بيبيلين_فيرسيون": "datalab_sdk.client.AsyncDatalabClient.create_pipeline_version",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_إنشاء_دوكومينت": "datalab_sdk.client.AsyncDatalabClient.create_document",
    "داتالاب_كلينت_اسينك_داتالاب_كلينت_إنشاء_وركفلو": "datalab_sdk.client.AsyncDatalabClient.create_workflow",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_إنشاء_يكستراكتيون_ستشيما": "datalab_sdk.client.AsyncDatalabClient.create_extraction_schema",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_احذف_ملف": "datalab_sdk.client.AsyncDatalabClient.delete_file",
    "داتالاب_كلينت_اسينك_داتالاب_كلينت_احذف_وركفلو": "datalab_sdk.client.AsyncDatalabClient.delete_workflow",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_احذف_يكستراكتيون_ستشيما": "datalab_sdk.client.AsyncDatalabClient.delete_extraction_schema",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_ارتشيف_بيبيلين": "datalab_sdk.client.AsyncDatalabClient.archive_pipeline",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_ارتشيف_كوستوم_بروسيسور": "datalab_sdk.client.AsyncDatalabClient.archive_custom_processor",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_تجاهل_بيبيلين_درافت": "datalab_sdk.client.AsyncDatalabClient.discard_pipeline_draft",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_تراك_تشانجيس": "datalab_sdk.client.AsyncDatalabClient.track_changes",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_بيبيلين": "datalab_sdk.client.AsyncDatalabClient.get_pipeline",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_بيبيلين_معدل": "datalab_sdk.client.AsyncDatalabClient.get_pipeline_rate",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_بيبيلين_يكسيكوتيون": "datalab_sdk.client.AsyncDatalabClient.get_pipeline_execution",
    "داتالاب_كلينت_اسينك_داتالاب_كلينت_جلب_ستيب_أنواع": "datalab_sdk.client.AsyncDatalabClient.get_step_types",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_ستيب_نتيجة": "datalab_sdk.client.AsyncDatalabClient.get_step_result",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_فورم_بارامس": "datalab_sdk.client.AsyncDatalabClient.get_form_params",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_كوستوم_بروسيسور_ستاتوس": "datalab_sdk.client.AsyncDatalabClient.get_custom_processor_status",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_ملف_دونلود_ورل": "datalab_sdk.client.AsyncDatalabClient.get_file_download_url",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_ملف_ميتاداتا": "datalab_sdk.client.AsyncDatalabClient.get_file_metadata",
    "داتالاب_كلينت_اسينك_داتالاب_كلينت_جلب_وركفلو": "datalab_sdk.client.AsyncDatalabClient.get_workflow",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_جلب_يكستراكتيون_ستشيما": "datalab_sdk.client.AsyncDatalabClient.get_extraction_schema",
    "داتالاب_كلينت_اسينك_داتالاب_كلينت_جلب_يكسيكوتيون_ستاتوس": "datalab_sdk.client.AsyncDatalabClient.get_execution_status",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_حدّث_بيبيلين": "datalab_sdk.client.AsyncDatalabClient.update_pipeline",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_حدّث_يكستراكتيون_ستشيما": "datalab_sdk.client.AsyncDatalabClient.update_extraction_schema",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_ساف_بيبيلين": "datalab_sdk.client.AsyncDatalabClient.save_pipeline",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_سيجمينت": "datalab_sdk.client.AsyncDatalabClient.segment",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_شغّل_بيبيلين": "datalab_sdk.client.AsyncDatalabClient.run_pipeline",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_شغّل_كوستوم_بروسيسور": "datalab_sdk.client.AsyncDatalabClient.run_custom_processor",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_شغّل_كوستوم_بيبيلين": "datalab_sdk.client.AsyncDatalabClient.run_custom_pipeline",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_ضبط_اكتيف_بروسيسور_فيرسيون": "datalab_sdk.client.AsyncDatalabClient.set_active_processor_version",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_فيل": "datalab_sdk.client.AsyncDatalabClient.fill",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_قائمة_بيبيلين_فيرسيونس": "datalab_sdk.client.AsyncDatalabClient.list_pipeline_versions",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_قائمة_بيبيلين_يكسيكوتيونس": "datalab_sdk.client.AsyncDatalabClient.list_pipeline_executions",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_قائمة_بيبيلينيس": "datalab_sdk.client.AsyncDatalabClient.list_pipelines",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_قائمة_فيليس": "datalab_sdk.client.AsyncDatalabClient.list_files",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_قائمة_كوستوم_بروسيسور_فيرسيونس": "datalab_sdk.client.AsyncDatalabClient.list_custom_processor_versions",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_قائمة_كوستوم_بروسيسورس": "datalab_sdk.client.AsyncDatalabClient.list_custom_processors",
    "داتالاب_كلينت_اسينك_داتالاب_كلينت_قائمة_وركفلوس": "datalab_sdk.client.AsyncDatalabClient.list_workflows",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_قائمة_يكستراكتيون_ستشيماس": "datalab_sdk.client.AsyncDatalabClient.list_extraction_schemas",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_كونفيرت": "datalab_sdk.client.AsyncDatalabClient.convert",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_وبلود_فيليس": "datalab_sdk.client.AsyncDatalabClient.upload_files",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_وكر": "datalab_sdk.client.AsyncDatalabClient.ocr",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_ونارتشيف_بيبيلين": "datalab_sdk.client.AsyncDatalabClient.unarchive_pipeline",
    "داتالاب_سدك_كلينت_اسينك_داتالاب_كلينت_يكستراكت": "datalab_sdk.client.AsyncDatalabClient.extract",
    "داتالاب_كلينت_اسينك_داتالاب_كلينت_يكسيكوت_وركفلو": "datalab_sdk.client.AsyncDatalabClient.execute_workflow",
    "داتالاب_سدك_كلينت_داتالاب_كلينت": "datalab_sdk.client.DatalabClient",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_إنشاء_بيبيلين": "datalab_sdk.client.DatalabClient.create_pipeline",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_إنشاء_بيبيلين_فيرسيون": "datalab_sdk.client.DatalabClient.create_pipeline_version",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_إنشاء_دوكومينت": "datalab_sdk.client.DatalabClient.create_document",
    "داتالاب_كلينت_داتالاب_كلينت_إنشاء_وركفلو": "datalab_sdk.client.DatalabClient.create_workflow",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_إنشاء_يكستراكتيون_ستشيما": "datalab_sdk.client.DatalabClient.create_extraction_schema",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_احذف_ملف": "datalab_sdk.client.DatalabClient.delete_file",
    "داتالاب_كلينت_داتالاب_كلينت_احذف_وركفلو": "datalab_sdk.client.DatalabClient.delete_workflow",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_احذف_يكستراكتيون_ستشيما": "datalab_sdk.client.DatalabClient.delete_extraction_schema",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_ارتشيف_بيبيلين": "datalab_sdk.client.DatalabClient.archive_pipeline",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_ارتشيف_كوستوم_بروسيسور": "datalab_sdk.client.DatalabClient.archive_custom_processor",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_تجاهل_بيبيلين_درافت": "datalab_sdk.client.DatalabClient.discard_pipeline_draft",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_تراك_تشانجيس": "datalab_sdk.client.DatalabClient.track_changes",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_بيبيلين": "datalab_sdk.client.DatalabClient.get_pipeline",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_بيبيلين_معدل": "datalab_sdk.client.DatalabClient.get_pipeline_rate",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_بيبيلين_يكسيكوتيون": "datalab_sdk.client.DatalabClient.get_pipeline_execution",
    "داتالاب_كلينت_داتالاب_كلينت_جلب_ستيب_أنواع": "datalab_sdk.client.DatalabClient.get_step_types",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_ستيب_نتيجة": "datalab_sdk.client.DatalabClient.get_step_result",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_كوستوم_بروسيسور_ستاتوس": "datalab_sdk.client.DatalabClient.get_custom_processor_status",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_ملف_دونلود_ورل": "datalab_sdk.client.DatalabClient.get_file_download_url",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_ملف_ميتاداتا": "datalab_sdk.client.DatalabClient.get_file_metadata",
    "داتالاب_كلينت_داتالاب_كلينت_جلب_وركفلو": "datalab_sdk.client.DatalabClient.get_workflow",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_جلب_يكستراكتيون_ستشيما": "datalab_sdk.client.DatalabClient.get_extraction_schema",
    "داتالاب_كلينت_داتالاب_كلينت_جلب_يكسيكوتيون_ستاتوس": "datalab_sdk.client.DatalabClient.get_execution_status",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_حدّث_بيبيلين": "datalab_sdk.client.DatalabClient.update_pipeline",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_حدّث_يكستراكتيون_ستشيما": "datalab_sdk.client.DatalabClient.update_extraction_schema",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_ساف_بيبيلين": "datalab_sdk.client.DatalabClient.save_pipeline",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_سيجمينت": "datalab_sdk.client.DatalabClient.segment",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_شغّل_بيبيلين": "datalab_sdk.client.DatalabClient.run_pipeline",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_شغّل_كوستوم_بروسيسور": "datalab_sdk.client.DatalabClient.run_custom_processor",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_شغّل_كوستوم_بيبيلين": "datalab_sdk.client.DatalabClient.run_custom_pipeline",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_ضبط_اكتيف_بروسيسور_فيرسيون": "datalab_sdk.client.DatalabClient.set_active_processor_version",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_فيل": "datalab_sdk.client.DatalabClient.fill",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_قائمة_بيبيلين_فيرسيونس": "datalab_sdk.client.DatalabClient.list_pipeline_versions",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_قائمة_بيبيلين_يكسيكوتيونس": "datalab_sdk.client.DatalabClient.list_pipeline_executions",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_قائمة_بيبيلينيس": "datalab_sdk.client.DatalabClient.list_pipelines",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_قائمة_فيليس": "datalab_sdk.client.DatalabClient.list_files",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_قائمة_كوستوم_بروسيسور_فيرسيونس": "datalab_sdk.client.DatalabClient.list_custom_processor_versions",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_قائمة_كوستوم_بروسيسورس": "datalab_sdk.client.DatalabClient.list_custom_processors",
    "داتالاب_كلينت_داتالاب_كلينت_قائمة_وركفلوس": "datalab_sdk.client.DatalabClient.list_workflows",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_قائمة_يكستراكتيون_ستشيماس": "datalab_sdk.client.DatalabClient.list_extraction_schemas",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_كونفيرت": "datalab_sdk.client.DatalabClient.convert",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_وبلود_فيليس": "datalab_sdk.client.DatalabClient.upload_files",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_وكر": "datalab_sdk.client.DatalabClient.ocr",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_ونارتشيف_بيبيلين": "datalab_sdk.client.DatalabClient.unarchive_pipeline",
    "داتالاب_سدك_كلينت_داتالاب_كلينت_يكستراكت": "datalab_sdk.client.DatalabClient.extract",
    "داتالاب_كلينت_داتالاب_كلينت_يكسيكوت_وركفلو": "datalab_sdk.client.DatalabClient.execute_workflow",
    "داتالاب_سدك_موديلس_OCR_خيارات": "datalab_sdk.models.OCROptions",
    "داتالاب_سدك_موديلس_OCR_نتيجة": "datalab_sdk.models.OCRResult",
    "داتالاب_سدك_موديلس_OCR_نتيجة_جلب_نص": "datalab_sdk.models.OCRResult.get_text",
    "داتالاب_سدك_موديلس_OCR_نتيجة_ساف_اوتبوت": "datalab_sdk.models.OCRResult.save_output",
    "داتالاب_سدك_موديلس_إنشاء_دوكومينت_نتيجة": "datalab_sdk.models.CreateDocumentResult",
    "داتالاب_سدك_موديلس_إنشاء_دوكومينت_نتيجة_ساف_اوتبوت": "datalab_sdk.models.CreateDocumentResult.save_output",
    "داتالاب_سدك_موديلس_بروسيسينج_خيارات": "datalab_sdk.models.ProcessingOptions",
    "داتالاب_سدك_موديلس_بروسيسينج_خيارات_إلى_فورم_بيانات": "datalab_sdk.models.ProcessingOptions.to_form_data",
    "داتالاب_سدك_موديلس_بيبيلين_إعداد": "datalab_sdk.models.PipelineConfig",
    "داتالاب_سدك_موديلس_بيبيلين_بروسيسور": "datalab_sdk.models.PipelineProcessor",
    "داتالاب_سدك_موديلس_بيبيلين_بروسيسور_إلى_قاموس": "datalab_sdk.models.PipelineProcessor.to_dict",
    "داتالاب_سدك_موديلس_بيبيلين_فيرسيون": "datalab_sdk.models.PipelineVersion",
    "داتالاب_سدك_موديلس_بيبيلين_يكسيكوتيون": "datalab_sdk.models.PipelineExecution",
    "داتالاب_سدك_موديلس_بيبيلين_يكسيكوتيون_ستيب_نتيجة": "datalab_sdk.models.PipelineExecutionStepResult",
    "داتالاب_سدك_موديلس_تراك_تشانجيس_خيارات": "datalab_sdk.models.TrackChangesOptions",
    "داتالاب_سدك_موديلس_سيجمينت_خيارات": "datalab_sdk.models.SegmentOptions",
    "داتالاب_سدك_موديلس_فورم_فيلينج_خيارات": "datalab_sdk.models.FormFillingOptions",
    "داتالاب_سدك_موديلس_فورم_فيلينج_خيارات_إلى_فورم_بيانات": "datalab_sdk.models.FormFillingOptions.to_form_data",
    "داتالاب_سدك_موديلس_فورم_فيلينج_نتيجة": "datalab_sdk.models.FormFillingResult",
    "داتالاب_سدك_موديلس_فورم_فيلينج_نتيجة_ساف_اوتبوت": "datalab_sdk.models.FormFillingResult.save_output",
    "داتالاب_سدك_موديلس_كوستوم_بروسيسور": "datalab_sdk.models.CustomProcessor",
    "داتالاب_سدك_موديلس_كوستوم_بروسيسور_خيارات": "datalab_sdk.models.CustomProcessorOptions",
    "داتالاب_سدك_موديلس_كوستوم_بروسيسور_فيرسيون": "datalab_sdk.models.CustomProcessorVersion",
    "داتالاب_سدك_موديلس_كونفيرت_خيارات": "datalab_sdk.models.ConvertOptions",
    "داتالاب_سدك_موديلس_كونفيرت_خيارات_إلى_فورم_بيانات": "datalab_sdk.models.ConvertOptions.to_form_data",
    "داتالاب_سدك_موديلس_كونفيرسيون_نتيجة": "datalab_sdk.models.ConversionResult",
    "داتالاب_سدك_موديلس_كونفيرسيون_نتيجة_ساف_اوتبوت": "datalab_sdk.models.ConversionResult.save_output",
    "داتالاب_سدك_موديلس_ملف_نتيجة": "datalab_sdk.models.FileResult",
    "داتالاب_سدك_موديلس_وبلوديد_ملف_ميتاداتا": "datalab_sdk.models.UploadedFileMetadata",
    "داتالاب_موديلس_وركفلو": "datalab_sdk.models.Workflow",
    "داتالاب_موديلس_وركفلو_إلى_قاموس": "datalab_sdk.models.Workflow.to_dict",
    "داتالاب_موديلس_وركفلو_ستيب": "datalab_sdk.models.WorkflowStep",
    "داتالاب_موديلس_وركفلو_ستيب_إلى_قاموس": "datalab_sdk.models.WorkflowStep.to_dict",
    "داتالاب_موديلس_وركفلو_يكسيكوتيون": "datalab_sdk.models.WorkflowExecution",
    "داتالاب_موديلس_وركفلو_يكسيكوتيون_ساف_اوتبوت": "datalab_sdk.models.WorkflowExecution.save_output",
    "داتالاب_سدك_موديلس_يكستراكت_خيارات": "datalab_sdk.models.ExtractOptions",
    "داتالاب_سدك_موديلس_يكستراكت_خيارات_إلى_فورم_بيانات": "datalab_sdk.models.ExtractOptions.to_form_data",
    "داتالاب_سدك_موديلس_يكستراكتيون_ستشيما": "datalab_sdk.models.ExtractionSchema",
    "داتالاب_موديلس_ينبوت_إعداد": "datalab_sdk.models.InputConfig",
    "داتالاب_موديلس_ينبوت_إعداد_إلى_قاموس": "datalab_sdk.models.InputConfig.to_dict",
    "داتالاب_سدك_يكسيبتيونس_داتالاب_API_خطأ": "datalab_sdk.exceptions.DatalabAPIError",
    "داتالاب_سدك_يكسيبتيونس_داتالاب_خطأ": "datalab_sdk.exceptions.DatalabError",
    "داتالاب_سدك_يكسيبتيونس_داتالاب_فاليداتيون_خطأ": "datalab_sdk.exceptions.DatalabValidationError",
    "داتالاب_سدك_يكسيبتيونس_داتالاب_ملف_خطأ": "datalab_sdk.exceptions.DatalabFileError",
    "داتالاب_سدك_يكسيبتيونس_داتالاب_مهلة_خطأ": "datalab_sdk.exceptions.DatalabTimeoutError",
}

DATALAB_PYTHON_SDK_CONSTS = {
}

IMPORT_MODULES = ['datalab_sdk', 'datalab_sdk.cli', 'datalab_sdk.client', 'datalab_sdk.exceptions', 'datalab_sdk.models', 'datalab_sdk.settings']
IMPORT_CHECK = r"(?<![\w.])(?:datalab_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATALAB_PYTHON_SDK_HELP = [
    "# datalab_python_sdk - مكتبة datalab_python_sdk — مكتبة datalab_sdk للغة APL للغة APL",
]

_DATALAB_PYTHON_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datalab_python_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATALAB_PYTHON_SDK_CONSTS:
        return DATALAB_PYTHON_SDK_CONSTS[word]
    if word in DATALAB_PYTHON_SDK_FUNCS:
        return DATALAB_PYTHON_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATALAB_PYTHON_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATALAB_PYTHON_SDK_TOKEN.sub(_datalab_python_sdk_replace, text)
