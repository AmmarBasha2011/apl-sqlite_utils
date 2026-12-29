Last updated: 2026-12-02

# مكتبة sqlite_utils للغة APL

أدوات SQLite السريعة. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sqlite_utils`.

## التثبيت

```
عمار مكتبة تحميل sqlite_utils
```

أو من داخل مشروعك:

```apl
استورد sqlite_utils
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sqlite_utils`، فلازم تكون متسطبة:

```
pip install sqlite-utils
```

## الكلمات اللي بتضيفها

**187 عنصراً عربياً** (الدوال: 182، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `إس_كيو_يوتيلز_إنشاء_تابل_بارسير_بارس_اوتوينكريمينت` | `sqlite_utils.create_table_parser.parse_autoincrement` | دالة |
| `إس_كيو_يوتيلز_إنشاء_تابل_بارسير_بارس_تشيكس` | `sqlite_utils.create_table_parser.parse_checks` | دالة |
| `إس_كيو_يوتيلز_إنشاء_تابل_بارسير_بارس_خطأ` | `sqlite_utils.create_table_parser.ParseError` | دالة |
| `إس_كيو_يوتيلز_إنشاء_تابل_بارسير_بارس_كولومن_كولاتيونس` | `sqlite_utils.create_table_parser.parse_column_collations` | دالة |
| `إس_كيو_يوتيلز_إنشاء_تابل_بارسير_بارس_كولومن_كومينتس` | `sqlite_utils.create_table_parser.parse_column_comments` | دالة |
| `إس_كيو_يوتيلز_إنشاء_تابل_بارسير_بارس_ونيكويس` | `sqlite_utils.create_table_parser.parse_uniques` | دالة |
| `إس_كيو_يوتيلز_إنشاء_تابل_بارسير_تشيك` | `sqlite_utils.create_table_parser.Check` | دالة |
| `إس_كيو_يوتيلز_إنشاء_تابل_بارسير_تشيك_ريفيرينسيس_يدينتيفير` | `sqlite_utils.create_table_parser.check_references_identifier` | دالة |
| `إس_كيو_يوتيلز_إنشاء_تابل_بارسير_ريوريت_تشيك_يكسبريسيون` | `sqlite_utils.create_table_parser.rewrite_check_expression` | دالة |
| `إس_كيو_يوتيلز_إنشاء_تابل_بارسير_سقل_نهاية_ين_سطر_كومينت` | `sqlite_utils.create_table_parser.sql_ends_in_line_comment` | دالة |
| `إس_كيو_يوتيلز_إنشاء_تابل_بارسير_فريد` | `sqlite_utils.create_table_parser.Unique` | دالة |
| `إس_كيو_يوتيلز_إنشاء_تابل_بارسير_فريد_كولومن` | `sqlite_utils.create_table_parser.UniqueColumn` | دالة |
| `إس_كيو_يوتيلز_إنشاء_تابل_بارسير_كولومن_كومينتس` | `sqlite_utils.create_table_parser.ColumnComments` | دالة |
| `إس_كيو_يوتيلز_بلوجينس_جلب_بلوجينس` | `sqlite_utils.plugins.get_plugins` | دالة |
| `إس_كيو_يوتيلز_بلوجينس_ينسور_بلوجينس_لوديد` | `sqlite_utils.plugins.ensure_plugins_loaded` | دالة |
| `إس_كيو_يوتيلز_دب_X_فهرس` | `sqlite_utils.db.XIndex` | دالة |
| `إس_كيو_يوتيلز_دب_X_فهرس_كولومن` | `sqlite_utils.db.XIndexColumn` | دالة |
| `إس_كيو_يوتيلز_دب_افتراضي` | `sqlite_utils.db.Default` | دالة |
| `إس_كيو_يوتيلز_دب_التير_خطأ` | `sqlite_utils.db.AlterError` | دالة |
| `إس_كيو_يوتيلز_دب_باد_بريماري_مفتاح` | `sqlite_utils.db.BadPrimaryKey` | دالة |
| `إس_كيو_يوتيلز_دب_باد_مولتي_قيم` | `sqlite_utils.db.BadMultiValues` | دالة |
| `إس_كيو_يوتيلز_دب_بريماري_مفتاح_ريكويريد` | `sqlite_utils.db.PrimaryKeyRequired` | دالة |
| `إس_كيو_يوتيلز_دب_تابل` | `sqlite_utils.db.Table` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_أدرج` | `sqlite_utils.db.Table.insert` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_أدرج_كل` | `sqlite_utils.db.Table.insert_all` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_أدرج_مقطع` | `sqlite_utils.db.Table.insert_chunk` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_أسقط` | `sqlite_utils.db.Table.drop` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_أسقط_فهرس` | `sqlite_utils.db.Table.drop_index` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_أضف_جيوميتري_كولومن` | `sqlite_utils.db.Table.add_geometry_column` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_أضف_فوريجن_مفتاح` | `sqlite_utils.db.Table.add_foreign_key` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_أضف_كولومن` | `sqlite_utils.db.Table.add_column` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_أضف_ميسينج_كولومنس` | `sqlite_utils.db.Table.add_missing_columns` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_إنشاء` | `sqlite_utils.db.Table.create` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_إنشاء_سباتيال_فهرس` | `sqlite_utils.db.Table.create_spatial_index` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_إنشاء_فهرس` | `sqlite_utils.db.Table.create_index` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_احذف` | `sqlite_utils.db.Table.delete` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_احذف_وهير` | `sqlite_utils.db.Table.delete_where` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_اناليز` | `sqlite_utils.db.Table.analyze` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_اناليز_كولومن` | `sqlite_utils.db.Table.analyze_column` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_بوبولات_فتس` | `sqlite_utils.db.Table.populate_fts` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_بويلد_أدرج_كويريس_اند_بارامس` | `sqlite_utils.db.Table.build_insert_queries_and_params` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_ترانسفورم` | `sqlite_utils.db.Table.transform` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_ترانسفورم_سقل` | `sqlite_utils.db.Table.transform_sql` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_جلب` | `sqlite_utils.db.Table.get` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_جويس_فوريجن_تابل` | `sqlite_utils.db.Table.guess_foreign_table` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_جويس_فوريجن_كولومن` | `sqlite_utils.db.Table.guess_foreign_column` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_حدّث` | `sqlite_utils.db.Table.update` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_دوبليكات` | `sqlite_utils.db.Table.duplicate` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_ديتيكت_فتس` | `sqlite_utils.db.Table.detect_fts` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_ديسابل_فتس` | `sqlite_utils.db.Table.disable_fts` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_ريبويلد_فتس` | `sqlite_utils.db.Table.rebuild_fts` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_سيرتش` | `sqlite_utils.db.Table.search` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_سيرتش_سقل` | `sqlite_utils.db.Table.search_sql` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_قيمة_ور_افتراضي` | `sqlite_utils.db.Table.value_or_default` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_كونفيرت` | `sqlite_utils.db.Table.convert` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_لوكوب` | `sqlite_utils.db.Table.lookup` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_م_2_م` | `sqlite_utils.db.Table.m2m` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_وبتيميز` | `sqlite_utils.db.Table.optimize` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_وبسيرت` | `sqlite_utils.db.Table.upsert` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_وبسيرت_كل` | `sqlite_utils.db.Table.upsert_all` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_يكستراكت` | `sqlite_utils.db.Table.extract` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_يكسيستس` | `sqlite_utils.db.Table.exists` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_ينابل_فتس` | `sqlite_utils.db.Table.enable_fts` | دالة |
| `إس_كيو_يوتيلز_دب_تابل_ينابل_كاونتس` | `sqlite_utils.db.Table.enable_counts` | دالة |
| `إس_كيو_يوتيلز_دب_ترانساكتيون_خطأ` | `sqlite_utils.db.TransactionError` | دالة |
| `إس_كيو_يوتيلز_دب_ترانسفورم_خطأ` | `sqlite_utils.db.TransformError` | دالة |
| `إس_كيو_يوتيلز_دب_تريجير` | `sqlite_utils.db.Trigger` | دالة |
| `إس_كيو_يوتيلز_دب_جسونيفي_يف_نيديد` | `sqlite_utils.db.jsonify_if_needed` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس` | `sqlite_utils.db.Database` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_أضف_فوريجن_مفاتيح` | `sqlite_utils.db.Database.add_foreign_keys` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_أغلق` | `sqlite_utils.db.Database.close` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_إنشاء_تابل` | `sqlite_utils.db.Database.create_table` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_إنشاء_تابل_سقل` | `sqlite_utils.db.Database.create_table_sql` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_إنشاء_عرض` | `sqlite_utils.db.Database.create_view` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_اتاتش` | `sqlite_utils.db.Database.attach` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_اتوميك` | `sqlite_utils.db.Database.atomic` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_اناليز` | `sqlite_utils.db.Database.analyze` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_بداية` | `sqlite_utils.db.Database.begin` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_تابل` | `sqlite_utils.db.Database.table` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_تابل_ناميس` | `sqlite_utils.db.Database.table_names` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_تراسير` | `sqlite_utils.db.Database.tracer` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_ديسابل_وال` | `sqlite_utils.db.Database.disable_wal` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_رولباك` | `sqlite_utils.db.Database.rollback` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_ريجيستير_فتس_4_بم_25` | `sqlite_utils.db.Database.register_fts4_bm25` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_ريجيستير_فونكتيون` | `sqlite_utils.db.Database.register_function` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_ريسولف_فوريجن_مفاتيح` | `sqlite_utils.db.Database.resolve_foreign_keys` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_ريسيت_كاونتس` | `sqlite_utils.db.Database.reset_counts` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_رينام_تابل` | `sqlite_utils.db.Database.rename_table` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_عرض` | `sqlite_utils.db.Database.view` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_عرض_ناميس` | `sqlite_utils.db.Database.view_names` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_فاكوم` | `sqlite_utils.db.Database.vacuum` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_فهرس_فوريجن_مفاتيح` | `sqlite_utils.db.Database.index_foreign_keys` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_كوت` | `sqlite_utils.db.Database.quote` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_كوت_افتراضي_قيمة` | `sqlite_utils.db.Database.quote_default_value` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_كوت_فتس` | `sqlite_utils.db.Database.quote_fts` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_كوميت` | `sqlite_utils.db.Database.commit` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_كويري` | `sqlite_utils.db.Database.query` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_م_2_م_تابل_كانديداتيس` | `sqlite_utils.db.Database.m2m_table_candidates` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_مخزّن_كاونتس` | `sqlite_utils.db.Database.cached_counts` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_يتيردومب` | `sqlite_utils.db.Database.iterdump` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_يكسيكوت` | `sqlite_utils.db.Database.execute` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_يكسيكوت_ريتورنينج_ديكتس` | `sqlite_utils.db.Database.execute_returning_dicts` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_يكسيكوتيسكريبت` | `sqlite_utils.db.Database.executescript` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_ينابل_كاونتس` | `sqlite_utils.db.Database.enable_counts` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_ينابل_وال` | `sqlite_utils.db.Database.enable_wal` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_ينسور_اوتوكوميت_عند` | `sqlite_utils.db.Database.ensure_autocommit_on` | دالة |
| `إس_كيو_يوتيلز_دب_داتاباس_ينيت_سباتياليت` | `sqlite_utils.db.Database.init_spatialite` | دالة |
| `إس_كيو_يوتيلز_دب_ديسك_فهرس` | `sqlite_utils.db.DescIndex` | دالة |
| `إس_كيو_يوتيلز_دب_ريسولف_كاسينج` | `sqlite_utils.db.resolve_casing` | دالة |
| `إس_كيو_يوتيلز_دب_ريسولف_يكستراكتس` | `sqlite_utils.db.resolve_extracts` | دالة |
| `إس_كيو_يوتيلز_دب_عرض` | `sqlite_utils.db.View` | دالة |
| `إس_كيو_يوتيلز_دب_عرض_أسقط` | `sqlite_utils.db.View.drop` | دالة |
| `إس_كيو_يوتيلز_دب_عرض_يكسيستس` | `sqlite_utils.db.View.exists` | دالة |
| `إس_كيو_يوتيلز_دب_فهرس` | `sqlite_utils.db.Index` | دالة |
| `إس_كيو_يوتيلز_دب_فوريجن_مفتاح` | `sqlite_utils.db.ForeignKey` | دالة |
| `إس_كيو_يوتيلز_دب_فولد_يدينتيفير_كاس` | `sqlite_utils.db.fold_identifier_case` | دالة |
| `إس_كيو_يوتيلز_دب_كوت_يدينتيفير` | `sqlite_utils.db.quote_identifier` | دالة |
| `إس_كيو_يوتيلز_دب_كولومن` | `sqlite_utils.db.Column` | دالة |
| `إس_كيو_يوتيلز_دب_كولومن_ديتيلس` | `sqlite_utils.db.ColumnDetails` | دالة |
| `إس_كيو_يوتيلز_دب_كويريابل` | `sqlite_utils.db.Queryable` | دالة |
| `إس_كيو_يوتيلز_دب_كويريابل_بكس_اند_روس_وهير` | `sqlite_utils.db.Queryable.pks_and_rows_where` | دالة |
| `إس_كيو_يوتيلز_دب_كويريابل_روس_وهير` | `sqlite_utils.db.Queryable.rows_where` | دالة |
| `إس_كيو_يوتيلز_دب_كويريابل_عدد_وهير` | `sqlite_utils.db.Queryable.count_where` | دالة |
| `إس_كيو_يوتيلز_دب_كويريابل_يكسيستس` | `sqlite_utils.db.Queryable.exists` | دالة |
| `إس_كيو_يوتيلز_دب_كويريابل_يكسيكوت_عدد` | `sqlite_utils.db.Queryable.execute_count` | دالة |
| `إس_كيو_يوتيلز_دب_نو_تابل` | `sqlite_utils.db.NoTable` | دالة |
| `إس_كيو_يوتيلز_دب_نو_عرض` | `sqlite_utils.db.NoView` | دالة |
| `إس_كيو_يوتيلز_دب_نو_وبفياوس_تابل` | `sqlite_utils.db.NoObviousTable` | دالة |
| `إس_كيو_يوتيلز_دب_نوت_فاوند_خطأ` | `sqlite_utils.db.NotFoundError` | دالة |
| `إس_كيو_يوتيلز_دب_ينفاليد_كولومنس` | `sqlite_utils.db.InvalidColumns` | دالة |
| `إس_كيو_يوتيلز_ريسيبيس_بارسيدات` | `sqlite_utils.recipes.parsedate` | دالة |
| `إس_كيو_يوتيلز_ريسيبيس_بارسيداتيتيم` | `sqlite_utils.recipes.parsedatetime` | دالة |
| `إس_كيو_يوتيلز_ريسيبيس_جسونسبليت` | `sqlite_utils.recipes.jsonsplit` | دالة |
| `إس_كيو_يوتيلز_كلي_أدرج_وبسيرت_خيارات` | `sqlite_utils.cli.insert_upsert_options` | دالة |
| `إس_كيو_يوتيلز_كلي_أدرج_وبسيرت_يمبليمينتاتيون` | `sqlite_utils.cli.insert_upsert_implementation` | دالة |
| `إس_كيو_يوتيلز_كلي_اوتبوت_خيارات` | `sqlite_utils.cli.output_options` | دالة |
| `إس_كيو_يوتيلز_كلي_اوتبوت_روس` | `sqlite_utils.cli.output_rows` | دالة |
| `إس_كيو_يوتيلز_كلي_جسون_بيناري` | `sqlite_utils.cli.json_binary` | دالة |
| `إس_كيو_يوتيلز_كلي_حمّل_يكستينسيون_خيار` | `sqlite_utils.cli.load_extension_option` | دالة |
| `إس_كيو_يوتيلز_كلي_فونكتيونس_خيار` | `sqlite_utils.cli.functions_option` | دالة |
| `إس_كيو_يوتيلز_كلي_فيريفي_هل_قاموس` | `sqlite_utils.cli.verify_is_dict` | دالة |
| `إس_كيو_يوتيلز_كلي_كاس_ينسينسيتيف_تشويك` | `sqlite_utils.cli.CaseInsensitiveChoice` | دالة |
| `إس_كيو_يوتيلز_كلي_كاس_ينسينسيتيف_تشويك_كونفيرت` | `sqlite_utils.cli.CaseInsensitiveChoice.convert` | دالة |
| `إس_كيو_يوتيلز_كلي_ميب_جسون` | `sqlite_utils.cli.maybe_json` | دالة |
| `إس_كيو_يوتيلز_كلي_ونيكود_ديكود_خطأ_فور_مسار` | `sqlite_utils.cli.UnicodeDecodeErrorForPath` | دالة |
| `إس_كيو_يوتيلز_كلي_يمبورت_خيارات` | `sqlite_utils.cli.import_options` | دالة |
| `إس_كيو_يوتيلز_ميجراتيونس_ميجراتيونس` | `sqlite_utils.migrations.Migrations` | دالة |
| `إس_كيو_يوتيلز_ميجراتيونس_ميجراتيونس_ابلي` | `sqlite_utils.migrations.Migrations.apply` | دالة |
| `إس_كيو_يوتيلز_ميجراتيونس_ميجراتيونس_ابليد` | `sqlite_utils.migrations.Migrations.applied` | دالة |
| `إس_كيو_يوتيلز_ميجراتيونس_ميجراتيونس_بيندينج` | `sqlite_utils.migrations.Migrations.pending` | دالة |
| `إس_كيو_يوتيلز_ميجراتيونس_ميجراتيونس_ينسور_ميجراتيونس_تابل` | `sqlite_utils.migrations.Migrations.ensure_migrations_table` | دالة |
| `إس_كيو_يوتيلز_هوكسبيكس_بريبار_كونيكتيون` | `sqlite_utils.hookspecs.prepare_connection` | دالة |
| `إس_كيو_يوتيلز_هوكسبيكس_ريجيستير_كوماندس` | `sqlite_utils.hookspecs.register_commands` | دالة |
| `إس_كيو_يوتيلز_وتيلس_ANY` | `sqlite_utils.utils.ANY` | دالة |
| `إس_كيو_يوتيلز_وتيلس_أنواع_فور_كولومن_أنواع` | `sqlite_utils.utils.types_for_column_types` | دالة |
| `إس_كيو_يوتيلز_وتيلس_بروجريسبار` | `sqlite_utils.utils.progressbar` | دالة |
| `إس_كيو_يوتيلز_وتيلس_تشونكس` | `sqlite_utils.utils.chunks` | دالة |
| `إس_كيو_يوتيلز_وتيلس_جد_سباتياليت` | `sqlite_utils.utils.find_spatialite` | دالة |
| `إس_كيو_يوتيلز_وتيلس_حدّث_غلاف` | `sqlite_utils.utils.UpdateWrapper` | دالة |
| `إس_كيو_يوتيلز_وتيلس_حدّث_غلاف_اقرأ` | `sqlite_utils.utils.UpdateWrapper.read` | دالة |
| `إس_كيو_يوتيلز_وتيلس_ديدوب_مفاتيح` | `sqlite_utils.utils.dedupe_keys` | دالة |
| `إس_كيو_يوتيلز_وتيلس_ديكود_أساس_64_قيم` | `sqlite_utils.utils.decode_base64_values` | دالة |
| `إس_كيو_يوتيلز_وتيلس_رو_خطأ` | `sqlite_utils.utils.RowError` | دالة |
| `إس_كيو_يوتيلز_وتيلس_روس_فروم_ملف` | `sqlite_utils.utils.rows_from_file` | دالة |
| `إس_كيو_يوتيلز_وتيلس_روس_فروم_ملف_باد_JSON` | `sqlite_utils.utils.RowsFromFileBadJSON` | دالة |
| `إس_كيو_يوتيلز_وتيلس_روس_فروم_ملف_خطأ` | `sqlite_utils.utils.RowsFromFileError` | دالة |
| `إس_كيو_يوتيلز_وتيلس_سطّح` | `sqlite_utils.utils.flatten` | دالة |
| `إس_كيو_يوتيلز_وتيلس_سوجيست_كولومن_أنواع` | `sqlite_utils.utils.suggest_column_types` | دالة |
| `إس_كيو_يوتيلز_وتيلس_فورمات` | `sqlite_utils.utils.Format` | دالة |
| `إس_كيو_يوتيلز_وتيلس_قيمة_تراكير` | `sqlite_utils.utils.ValueTracker` | دالة |
| `إس_كيو_يوتيلز_وتيلس_قيمة_تراكير_تيست_عشري` | `sqlite_utils.utils.ValueTracker.test_float` | دالة |
| `إس_كيو_يوتيلز_وتيلس_قيمة_تراكير_تيست_ينتيجير` | `sqlite_utils.utils.ValueTracker.test_integer` | دالة |
| `إس_كيو_يوتيلز_وتيلس_قيمة_تراكير_جلب_تيستس` | `sqlite_utils.utils.ValueTracker.get_tests` | دالة |
| `إس_كيو_يوتيلز_وتيلس_قيمة_تراكير_يفالوات` | `sqlite_utils.utils.ValueTracker.evaluate` | دالة |
| `إس_كيو_يوتيلز_وتيلس_كولومن_افينيتي` | `sqlite_utils.utils.column_affinity` | دالة |
| `إس_كيو_يوتيلز_وتيلس_ماكسيميز_كسف_فيلد_حجم_حد` | `sqlite_utils.utils.maximize_csv_field_size_limit` | دالة |
| `إس_كيو_يوتيلز_وتيلس_ملف_بروجريس` | `sqlite_utils.utils.file_progress` | دالة |
| `إس_كيو_يوتيلز_وتيلس_نوع_تراكير` | `sqlite_utils.utils.TypeTracker` | دالة |
| `إس_كيو_يوتيلز_وتيلس_نوع_تراكير_وراب` | `sqlite_utils.utils.TypeTracker.wrap` | دالة |
| `إس_كيو_يوتيلز_وتيلس_نول_بروجريس_بار` | `sqlite_utils.utils.NullProgressBar` | دالة |
| `إس_كيو_يوتيلز_وتيلس_نول_بروجريس_بار_حدّث` | `sqlite_utils.utils.NullProgressBar.update` | دالة |
| `إس_كيو_يوتيلز_وتيلس_هاش_ريكورد` | `sqlite_utils.utils.hash_record` | دالة |
| `إس_كيو_يوتيلز_دب_سقليت_MAX_VARS` | `sqlite_utils.db.SQLITE_MAX_VARS` | ثابت |
| `إس_كيو_يوتيلز_كلي_ونيكود_ERROR` | `sqlite_utils.cli.UNICODE_ERROR` | ثابت |
| `إس_كيو_يوتيلز_ميجراتيونس_TYPE_تشيكينج` | `sqlite_utils.migrations.TYPE_CHECKING` | ثابت |
| `إس_كيو_يوتيلز_وتيلس_TYPE_تشيكينج` | `sqlite_utils.utils.TYPE_CHECKING` | ثابت |
| `إس_كيو_يوتيلز_وتيلس_وريجينال_CSV_FIELD_SIZE_LIMIT` | `sqlite_utils.utils.ORIGINAL_CSV_FIELD_SIZE_LIMIT` | ثابت |
