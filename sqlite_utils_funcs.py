"""مولّد تلقائياً — مكتبة sqlite_utils لـ APL.

أدوات SQLite السريعة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlite_utils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLITE_UTILS_FUNCS = {
    "إس_كيو_يوتيلز_إنشاء_تابل_بارسير_بارس_اوتوينكريمينت": "sqlite_utils.create_table_parser.parse_autoincrement",
    "إس_كيو_يوتيلز_إنشاء_تابل_بارسير_بارس_تشيكس": "sqlite_utils.create_table_parser.parse_checks",
    "إس_كيو_يوتيلز_إنشاء_تابل_بارسير_بارس_خطأ": "sqlite_utils.create_table_parser.ParseError",
    "إس_كيو_يوتيلز_إنشاء_تابل_بارسير_بارس_كولومن_كولاتيونس": "sqlite_utils.create_table_parser.parse_column_collations",
    "إس_كيو_يوتيلز_إنشاء_تابل_بارسير_بارس_كولومن_كومينتس": "sqlite_utils.create_table_parser.parse_column_comments",
    "إس_كيو_يوتيلز_إنشاء_تابل_بارسير_بارس_ونيكويس": "sqlite_utils.create_table_parser.parse_uniques",
    "إس_كيو_يوتيلز_إنشاء_تابل_بارسير_تشيك": "sqlite_utils.create_table_parser.Check",
    "إس_كيو_يوتيلز_إنشاء_تابل_بارسير_تشيك_ريفيرينسيس_يدينتيفير": "sqlite_utils.create_table_parser.check_references_identifier",
    "إس_كيو_يوتيلز_إنشاء_تابل_بارسير_ريوريت_تشيك_يكسبريسيون": "sqlite_utils.create_table_parser.rewrite_check_expression",
    "إس_كيو_يوتيلز_إنشاء_تابل_بارسير_سقل_نهاية_ين_سطر_كومينت": "sqlite_utils.create_table_parser.sql_ends_in_line_comment",
    "إس_كيو_يوتيلز_إنشاء_تابل_بارسير_فريد": "sqlite_utils.create_table_parser.Unique",
    "إس_كيو_يوتيلز_إنشاء_تابل_بارسير_فريد_كولومن": "sqlite_utils.create_table_parser.UniqueColumn",
    "إس_كيو_يوتيلز_إنشاء_تابل_بارسير_كولومن_كومينتس": "sqlite_utils.create_table_parser.ColumnComments",
    "إس_كيو_يوتيلز_بلوجينس_جلب_بلوجينس": "sqlite_utils.plugins.get_plugins",
    "إس_كيو_يوتيلز_بلوجينس_ينسور_بلوجينس_لوديد": "sqlite_utils.plugins.ensure_plugins_loaded",
    "إس_كيو_يوتيلز_دب_X_فهرس": "sqlite_utils.db.XIndex",
    "إس_كيو_يوتيلز_دب_X_فهرس_كولومن": "sqlite_utils.db.XIndexColumn",
    "إس_كيو_يوتيلز_دب_افتراضي": "sqlite_utils.db.Default",
    "إس_كيو_يوتيلز_دب_التير_خطأ": "sqlite_utils.db.AlterError",
    "إس_كيو_يوتيلز_دب_باد_بريماري_مفتاح": "sqlite_utils.db.BadPrimaryKey",
    "إس_كيو_يوتيلز_دب_باد_مولتي_قيم": "sqlite_utils.db.BadMultiValues",
    "إس_كيو_يوتيلز_دب_بريماري_مفتاح_ريكويريد": "sqlite_utils.db.PrimaryKeyRequired",
    "إس_كيو_يوتيلز_دب_تابل": "sqlite_utils.db.Table",
    "إس_كيو_يوتيلز_دب_تابل_أدرج": "sqlite_utils.db.Table.insert",
    "إس_كيو_يوتيلز_دب_تابل_أدرج_كل": "sqlite_utils.db.Table.insert_all",
    "إس_كيو_يوتيلز_دب_تابل_أدرج_مقطع": "sqlite_utils.db.Table.insert_chunk",
    "إس_كيو_يوتيلز_دب_تابل_أسقط": "sqlite_utils.db.Table.drop",
    "إس_كيو_يوتيلز_دب_تابل_أسقط_فهرس": "sqlite_utils.db.Table.drop_index",
    "إس_كيو_يوتيلز_دب_تابل_أضف_جيوميتري_كولومن": "sqlite_utils.db.Table.add_geometry_column",
    "إس_كيو_يوتيلز_دب_تابل_أضف_فوريجن_مفتاح": "sqlite_utils.db.Table.add_foreign_key",
    "إس_كيو_يوتيلز_دب_تابل_أضف_كولومن": "sqlite_utils.db.Table.add_column",
    "إس_كيو_يوتيلز_دب_تابل_أضف_ميسينج_كولومنس": "sqlite_utils.db.Table.add_missing_columns",
    "إس_كيو_يوتيلز_دب_تابل_إنشاء": "sqlite_utils.db.Table.create",
    "إس_كيو_يوتيلز_دب_تابل_إنشاء_سباتيال_فهرس": "sqlite_utils.db.Table.create_spatial_index",
    "إس_كيو_يوتيلز_دب_تابل_إنشاء_فهرس": "sqlite_utils.db.Table.create_index",
    "إس_كيو_يوتيلز_دب_تابل_احذف": "sqlite_utils.db.Table.delete",
    "إس_كيو_يوتيلز_دب_تابل_احذف_وهير": "sqlite_utils.db.Table.delete_where",
    "إس_كيو_يوتيلز_دب_تابل_اناليز": "sqlite_utils.db.Table.analyze",
    "إس_كيو_يوتيلز_دب_تابل_اناليز_كولومن": "sqlite_utils.db.Table.analyze_column",
    "إس_كيو_يوتيلز_دب_تابل_بوبولات_فتس": "sqlite_utils.db.Table.populate_fts",
    "إس_كيو_يوتيلز_دب_تابل_بويلد_أدرج_كويريس_اند_بارامس": "sqlite_utils.db.Table.build_insert_queries_and_params",
    "إس_كيو_يوتيلز_دب_تابل_ترانسفورم": "sqlite_utils.db.Table.transform",
    "إس_كيو_يوتيلز_دب_تابل_ترانسفورم_سقل": "sqlite_utils.db.Table.transform_sql",
    "إس_كيو_يوتيلز_دب_تابل_جلب": "sqlite_utils.db.Table.get",
    "إس_كيو_يوتيلز_دب_تابل_جويس_فوريجن_تابل": "sqlite_utils.db.Table.guess_foreign_table",
    "إس_كيو_يوتيلز_دب_تابل_جويس_فوريجن_كولومن": "sqlite_utils.db.Table.guess_foreign_column",
    "إس_كيو_يوتيلز_دب_تابل_حدّث": "sqlite_utils.db.Table.update",
    "إس_كيو_يوتيلز_دب_تابل_دوبليكات": "sqlite_utils.db.Table.duplicate",
    "إس_كيو_يوتيلز_دب_تابل_ديتيكت_فتس": "sqlite_utils.db.Table.detect_fts",
    "إس_كيو_يوتيلز_دب_تابل_ديسابل_فتس": "sqlite_utils.db.Table.disable_fts",
    "إس_كيو_يوتيلز_دب_تابل_ريبويلد_فتس": "sqlite_utils.db.Table.rebuild_fts",
    "إس_كيو_يوتيلز_دب_تابل_سيرتش": "sqlite_utils.db.Table.search",
    "إس_كيو_يوتيلز_دب_تابل_سيرتش_سقل": "sqlite_utils.db.Table.search_sql",
    "إس_كيو_يوتيلز_دب_تابل_قيمة_ور_افتراضي": "sqlite_utils.db.Table.value_or_default",
    "إس_كيو_يوتيلز_دب_تابل_كونفيرت": "sqlite_utils.db.Table.convert",
    "إس_كيو_يوتيلز_دب_تابل_لوكوب": "sqlite_utils.db.Table.lookup",
    "إس_كيو_يوتيلز_دب_تابل_م_2_م": "sqlite_utils.db.Table.m2m",
    "إس_كيو_يوتيلز_دب_تابل_وبتيميز": "sqlite_utils.db.Table.optimize",
    "إس_كيو_يوتيلز_دب_تابل_وبسيرت": "sqlite_utils.db.Table.upsert",
    "إس_كيو_يوتيلز_دب_تابل_وبسيرت_كل": "sqlite_utils.db.Table.upsert_all",
    "إس_كيو_يوتيلز_دب_تابل_يكستراكت": "sqlite_utils.db.Table.extract",
    "إس_كيو_يوتيلز_دب_تابل_يكسيستس": "sqlite_utils.db.Table.exists",
    "إس_كيو_يوتيلز_دب_تابل_ينابل_فتس": "sqlite_utils.db.Table.enable_fts",
    "إس_كيو_يوتيلز_دب_تابل_ينابل_كاونتس": "sqlite_utils.db.Table.enable_counts",
    "إس_كيو_يوتيلز_دب_ترانساكتيون_خطأ": "sqlite_utils.db.TransactionError",
    "إس_كيو_يوتيلز_دب_ترانسفورم_خطأ": "sqlite_utils.db.TransformError",
    "إس_كيو_يوتيلز_دب_تريجير": "sqlite_utils.db.Trigger",
    "إس_كيو_يوتيلز_دب_جسونيفي_يف_نيديد": "sqlite_utils.db.jsonify_if_needed",
    "إس_كيو_يوتيلز_دب_داتاباس": "sqlite_utils.db.Database",
    "إس_كيو_يوتيلز_دب_داتاباس_أضف_فوريجن_مفاتيح": "sqlite_utils.db.Database.add_foreign_keys",
    "إس_كيو_يوتيلز_دب_داتاباس_أغلق": "sqlite_utils.db.Database.close",
    "إس_كيو_يوتيلز_دب_داتاباس_إنشاء_تابل": "sqlite_utils.db.Database.create_table",
    "إس_كيو_يوتيلز_دب_داتاباس_إنشاء_تابل_سقل": "sqlite_utils.db.Database.create_table_sql",
    "إس_كيو_يوتيلز_دب_داتاباس_إنشاء_عرض": "sqlite_utils.db.Database.create_view",
    "إس_كيو_يوتيلز_دب_داتاباس_اتاتش": "sqlite_utils.db.Database.attach",
    "إس_كيو_يوتيلز_دب_داتاباس_اتوميك": "sqlite_utils.db.Database.atomic",
    "إس_كيو_يوتيلز_دب_داتاباس_اناليز": "sqlite_utils.db.Database.analyze",
    "إس_كيو_يوتيلز_دب_داتاباس_بداية": "sqlite_utils.db.Database.begin",
    "إس_كيو_يوتيلز_دب_داتاباس_تابل": "sqlite_utils.db.Database.table",
    "إس_كيو_يوتيلز_دب_داتاباس_تابل_ناميس": "sqlite_utils.db.Database.table_names",
    "إس_كيو_يوتيلز_دب_داتاباس_تراسير": "sqlite_utils.db.Database.tracer",
    "إس_كيو_يوتيلز_دب_داتاباس_ديسابل_وال": "sqlite_utils.db.Database.disable_wal",
    "إس_كيو_يوتيلز_دب_داتاباس_رولباك": "sqlite_utils.db.Database.rollback",
    "إس_كيو_يوتيلز_دب_داتاباس_ريجيستير_فتس_4_بم_25": "sqlite_utils.db.Database.register_fts4_bm25",
    "إس_كيو_يوتيلز_دب_داتاباس_ريجيستير_فونكتيون": "sqlite_utils.db.Database.register_function",
    "إس_كيو_يوتيلز_دب_داتاباس_ريسولف_فوريجن_مفاتيح": "sqlite_utils.db.Database.resolve_foreign_keys",
    "إس_كيو_يوتيلز_دب_داتاباس_ريسيت_كاونتس": "sqlite_utils.db.Database.reset_counts",
    "إس_كيو_يوتيلز_دب_داتاباس_رينام_تابل": "sqlite_utils.db.Database.rename_table",
    "إس_كيو_يوتيلز_دب_داتاباس_عرض": "sqlite_utils.db.Database.view",
    "إس_كيو_يوتيلز_دب_داتاباس_عرض_ناميس": "sqlite_utils.db.Database.view_names",
    "إس_كيو_يوتيلز_دب_داتاباس_فاكوم": "sqlite_utils.db.Database.vacuum",
    "إس_كيو_يوتيلز_دب_داتاباس_فهرس_فوريجن_مفاتيح": "sqlite_utils.db.Database.index_foreign_keys",
    "إس_كيو_يوتيلز_دب_داتاباس_كوت": "sqlite_utils.db.Database.quote",
    "إس_كيو_يوتيلز_دب_داتاباس_كوت_افتراضي_قيمة": "sqlite_utils.db.Database.quote_default_value",
    "إس_كيو_يوتيلز_دب_داتاباس_كوت_فتس": "sqlite_utils.db.Database.quote_fts",
    "إس_كيو_يوتيلز_دب_داتاباس_كوميت": "sqlite_utils.db.Database.commit",
    "إس_كيو_يوتيلز_دب_داتاباس_كويري": "sqlite_utils.db.Database.query",
    "إس_كيو_يوتيلز_دب_داتاباس_م_2_م_تابل_كانديداتيس": "sqlite_utils.db.Database.m2m_table_candidates",
    "إس_كيو_يوتيلز_دب_داتاباس_مخزّن_كاونتس": "sqlite_utils.db.Database.cached_counts",
    "إس_كيو_يوتيلز_دب_داتاباس_يتيردومب": "sqlite_utils.db.Database.iterdump",
    "إس_كيو_يوتيلز_دب_داتاباس_يكسيكوت": "sqlite_utils.db.Database.execute",
    "إس_كيو_يوتيلز_دب_داتاباس_يكسيكوت_ريتورنينج_ديكتس": "sqlite_utils.db.Database.execute_returning_dicts",
    "إس_كيو_يوتيلز_دب_داتاباس_يكسيكوتيسكريبت": "sqlite_utils.db.Database.executescript",
    "إس_كيو_يوتيلز_دب_داتاباس_ينابل_كاونتس": "sqlite_utils.db.Database.enable_counts",
    "إس_كيو_يوتيلز_دب_داتاباس_ينابل_وال": "sqlite_utils.db.Database.enable_wal",
    "إس_كيو_يوتيلز_دب_داتاباس_ينسور_اوتوكوميت_عند": "sqlite_utils.db.Database.ensure_autocommit_on",
    "إس_كيو_يوتيلز_دب_داتاباس_ينيت_سباتياليت": "sqlite_utils.db.Database.init_spatialite",
    "إس_كيو_يوتيلز_دب_ديسك_فهرس": "sqlite_utils.db.DescIndex",
    "إس_كيو_يوتيلز_دب_ريسولف_كاسينج": "sqlite_utils.db.resolve_casing",
    "إس_كيو_يوتيلز_دب_ريسولف_يكستراكتس": "sqlite_utils.db.resolve_extracts",
    "إس_كيو_يوتيلز_دب_عرض": "sqlite_utils.db.View",
    "إس_كيو_يوتيلز_دب_عرض_أسقط": "sqlite_utils.db.View.drop",
    "إس_كيو_يوتيلز_دب_عرض_يكسيستس": "sqlite_utils.db.View.exists",
    "إس_كيو_يوتيلز_دب_فهرس": "sqlite_utils.db.Index",
    "إس_كيو_يوتيلز_دب_فوريجن_مفتاح": "sqlite_utils.db.ForeignKey",
    "إس_كيو_يوتيلز_دب_فولد_يدينتيفير_كاس": "sqlite_utils.db.fold_identifier_case",
    "إس_كيو_يوتيلز_دب_كوت_يدينتيفير": "sqlite_utils.db.quote_identifier",
    "إس_كيو_يوتيلز_دب_كولومن": "sqlite_utils.db.Column",
    "إس_كيو_يوتيلز_دب_كولومن_ديتيلس": "sqlite_utils.db.ColumnDetails",
    "إس_كيو_يوتيلز_دب_كويريابل": "sqlite_utils.db.Queryable",
    "إس_كيو_يوتيلز_دب_كويريابل_بكس_اند_روس_وهير": "sqlite_utils.db.Queryable.pks_and_rows_where",
    "إس_كيو_يوتيلز_دب_كويريابل_روس_وهير": "sqlite_utils.db.Queryable.rows_where",
    "إس_كيو_يوتيلز_دب_كويريابل_عدد_وهير": "sqlite_utils.db.Queryable.count_where",
    "إس_كيو_يوتيلز_دب_كويريابل_يكسيستس": "sqlite_utils.db.Queryable.exists",
    "إس_كيو_يوتيلز_دب_كويريابل_يكسيكوت_عدد": "sqlite_utils.db.Queryable.execute_count",
    "إس_كيو_يوتيلز_دب_نو_تابل": "sqlite_utils.db.NoTable",
    "إس_كيو_يوتيلز_دب_نو_عرض": "sqlite_utils.db.NoView",
    "إس_كيو_يوتيلز_دب_نو_وبفياوس_تابل": "sqlite_utils.db.NoObviousTable",
    "إس_كيو_يوتيلز_دب_نوت_فاوند_خطأ": "sqlite_utils.db.NotFoundError",
    "إس_كيو_يوتيلز_دب_ينفاليد_كولومنس": "sqlite_utils.db.InvalidColumns",
    "إس_كيو_يوتيلز_ريسيبيس_بارسيدات": "sqlite_utils.recipes.parsedate",
    "إس_كيو_يوتيلز_ريسيبيس_بارسيداتيتيم": "sqlite_utils.recipes.parsedatetime",
    "إس_كيو_يوتيلز_ريسيبيس_جسونسبليت": "sqlite_utils.recipes.jsonsplit",
    "إس_كيو_يوتيلز_كلي_أدرج_وبسيرت_خيارات": "sqlite_utils.cli.insert_upsert_options",
    "إس_كيو_يوتيلز_كلي_أدرج_وبسيرت_يمبليمينتاتيون": "sqlite_utils.cli.insert_upsert_implementation",
    "إس_كيو_يوتيلز_كلي_اوتبوت_خيارات": "sqlite_utils.cli.output_options",
    "إس_كيو_يوتيلز_كلي_اوتبوت_روس": "sqlite_utils.cli.output_rows",
    "إس_كيو_يوتيلز_كلي_جسون_بيناري": "sqlite_utils.cli.json_binary",
    "إس_كيو_يوتيلز_كلي_حمّل_يكستينسيون_خيار": "sqlite_utils.cli.load_extension_option",
    "إس_كيو_يوتيلز_كلي_فونكتيونس_خيار": "sqlite_utils.cli.functions_option",
    "إس_كيو_يوتيلز_كلي_فيريفي_هل_قاموس": "sqlite_utils.cli.verify_is_dict",
    "إس_كيو_يوتيلز_كلي_كاس_ينسينسيتيف_تشويك": "sqlite_utils.cli.CaseInsensitiveChoice",
    "إس_كيو_يوتيلز_كلي_كاس_ينسينسيتيف_تشويك_كونفيرت": "sqlite_utils.cli.CaseInsensitiveChoice.convert",
    "إس_كيو_يوتيلز_كلي_ميب_جسون": "sqlite_utils.cli.maybe_json",
    "إس_كيو_يوتيلز_كلي_ونيكود_ديكود_خطأ_فور_مسار": "sqlite_utils.cli.UnicodeDecodeErrorForPath",
    "إس_كيو_يوتيلز_كلي_يمبورت_خيارات": "sqlite_utils.cli.import_options",
    "إس_كيو_يوتيلز_ميجراتيونس_ميجراتيونس": "sqlite_utils.migrations.Migrations",
    "إس_كيو_يوتيلز_ميجراتيونس_ميجراتيونس_ابلي": "sqlite_utils.migrations.Migrations.apply",
    "إس_كيو_يوتيلز_ميجراتيونس_ميجراتيونس_ابليد": "sqlite_utils.migrations.Migrations.applied",
    "إس_كيو_يوتيلز_ميجراتيونس_ميجراتيونس_بيندينج": "sqlite_utils.migrations.Migrations.pending",
    "إس_كيو_يوتيلز_ميجراتيونس_ميجراتيونس_ينسور_ميجراتيونس_تابل": "sqlite_utils.migrations.Migrations.ensure_migrations_table",
    "إس_كيو_يوتيلز_هوكسبيكس_بريبار_كونيكتيون": "sqlite_utils.hookspecs.prepare_connection",
    "إس_كيو_يوتيلز_هوكسبيكس_ريجيستير_كوماندس": "sqlite_utils.hookspecs.register_commands",
    "إس_كيو_يوتيلز_وتيلس_ANY": "sqlite_utils.utils.ANY",
    "إس_كيو_يوتيلز_وتيلس_أنواع_فور_كولومن_أنواع": "sqlite_utils.utils.types_for_column_types",
    "إس_كيو_يوتيلز_وتيلس_بروجريسبار": "sqlite_utils.utils.progressbar",
    "إس_كيو_يوتيلز_وتيلس_تشونكس": "sqlite_utils.utils.chunks",
    "إس_كيو_يوتيلز_وتيلس_جد_سباتياليت": "sqlite_utils.utils.find_spatialite",
    "إس_كيو_يوتيلز_وتيلس_حدّث_غلاف": "sqlite_utils.utils.UpdateWrapper",
    "إس_كيو_يوتيلز_وتيلس_حدّث_غلاف_اقرأ": "sqlite_utils.utils.UpdateWrapper.read",
    "إس_كيو_يوتيلز_وتيلس_ديدوب_مفاتيح": "sqlite_utils.utils.dedupe_keys",
    "إس_كيو_يوتيلز_وتيلس_ديكود_أساس_64_قيم": "sqlite_utils.utils.decode_base64_values",
    "إس_كيو_يوتيلز_وتيلس_رو_خطأ": "sqlite_utils.utils.RowError",
    "إس_كيو_يوتيلز_وتيلس_روس_فروم_ملف": "sqlite_utils.utils.rows_from_file",
    "إس_كيو_يوتيلز_وتيلس_روس_فروم_ملف_باد_JSON": "sqlite_utils.utils.RowsFromFileBadJSON",
    "إس_كيو_يوتيلز_وتيلس_روس_فروم_ملف_خطأ": "sqlite_utils.utils.RowsFromFileError",
    "إس_كيو_يوتيلز_وتيلس_سطّح": "sqlite_utils.utils.flatten",
    "إس_كيو_يوتيلز_وتيلس_سوجيست_كولومن_أنواع": "sqlite_utils.utils.suggest_column_types",
    "إس_كيو_يوتيلز_وتيلس_فورمات": "sqlite_utils.utils.Format",
    "إس_كيو_يوتيلز_وتيلس_قيمة_تراكير": "sqlite_utils.utils.ValueTracker",
    "إس_كيو_يوتيلز_وتيلس_قيمة_تراكير_تيست_عشري": "sqlite_utils.utils.ValueTracker.test_float",
    "إس_كيو_يوتيلز_وتيلس_قيمة_تراكير_تيست_ينتيجير": "sqlite_utils.utils.ValueTracker.test_integer",
    "إس_كيو_يوتيلز_وتيلس_قيمة_تراكير_جلب_تيستس": "sqlite_utils.utils.ValueTracker.get_tests",
    "إس_كيو_يوتيلز_وتيلس_قيمة_تراكير_يفالوات": "sqlite_utils.utils.ValueTracker.evaluate",
    "إس_كيو_يوتيلز_وتيلس_كولومن_افينيتي": "sqlite_utils.utils.column_affinity",
    "إس_كيو_يوتيلز_وتيلس_ماكسيميز_كسف_فيلد_حجم_حد": "sqlite_utils.utils.maximize_csv_field_size_limit",
    "إس_كيو_يوتيلز_وتيلس_ملف_بروجريس": "sqlite_utils.utils.file_progress",
    "إس_كيو_يوتيلز_وتيلس_نوع_تراكير": "sqlite_utils.utils.TypeTracker",
    "إس_كيو_يوتيلز_وتيلس_نوع_تراكير_وراب": "sqlite_utils.utils.TypeTracker.wrap",
    "إس_كيو_يوتيلز_وتيلس_نول_بروجريس_بار": "sqlite_utils.utils.NullProgressBar",
    "إس_كيو_يوتيلز_وتيلس_نول_بروجريس_بار_حدّث": "sqlite_utils.utils.NullProgressBar.update",
    "إس_كيو_يوتيلز_وتيلس_هاش_ريكورد": "sqlite_utils.utils.hash_record",
}

SQLITE_UTILS_CONSTS = {
    "إس_كيو_يوتيلز_دب_سقليت_MAX_VARS": "sqlite_utils.db.SQLITE_MAX_VARS",
    "إس_كيو_يوتيلز_كلي_ونيكود_ERROR": "sqlite_utils.cli.UNICODE_ERROR",
    "إس_كيو_يوتيلز_ميجراتيونس_TYPE_تشيكينج": "sqlite_utils.migrations.TYPE_CHECKING",
    "إس_كيو_يوتيلز_وتيلس_TYPE_تشيكينج": "sqlite_utils.utils.TYPE_CHECKING",
    "إس_كيو_يوتيلز_وتيلس_وريجينال_CSV_FIELD_SIZE_LIMIT": "sqlite_utils.utils.ORIGINAL_CSV_FIELD_SIZE_LIMIT",
}

IMPORT_MODULES = ['sqlite_utils', 'sqlite_utils.cli', 'sqlite_utils.create_table_parser', 'sqlite_utils.db', 'sqlite_utils.hookspecs', 'sqlite_utils.migrations', 'sqlite_utils.plugins', 'sqlite_utils.recipes', 'sqlite_utils.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sqlite_utils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLITE_UTILS_HELP = [
    "# sqlite_utils - أدوات SQLite السريعة",
]

_SQLITE_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlite_utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLITE_UTILS_CONSTS:
        return SQLITE_UTILS_CONSTS[word]
    if word in SQLITE_UTILS_FUNCS:
        return SQLITE_UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLITE_UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLITE_UTILS_TOKEN.sub(_sqlite_utils_replace, text)
