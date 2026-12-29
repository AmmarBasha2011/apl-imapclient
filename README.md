Last updated: 2026-12-02

# مكتبة imapclient للغة APL

عميل IMAP. كلمات عربية للغة APL تلف حزمة Python الحقيقية `imapclient`.

## التثبيت

```
عمار مكتبة تحميل imapclient
```

أو من داخل مشروعك:

```apl
استورد imapclient
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `imapclient`، فلازم تكون متسطبة:

```
pip install IMAPClient
```

## الكلمات اللي بتضيفها

**198 عنصراً عربياً** (الدوال: 162، الثوابت: 36).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `آي_ماب_كلاينت_إعداد_إنشاء_كلينت_فروم_إعداد` | `imapclient.config.create_client_from_config` | دالة |
| `آي_ماب_كلاينت_إعداد_بارس_إعداد_ملف` | `imapclient.config.parse_config_file` | دالة |
| `آي_ماب_كلاينت_إعداد_جلب_إعداد_ديفاولتس` | `imapclient.config.get_config_defaults` | دالة |
| `آي_ماب_كلاينت_إعداد_جلب_نص_إعداد_ديفاولتس` | `imapclient.config.get_string_config_defaults` | دالة |
| `آي_ماب_كلاينت_إعداد_جلب_وث_2_توكين` | `imapclient.config.get_oauth2_token` | دالة |
| `آي_ماب_كلاينت_إعداد_جيتينف` | `imapclient.config.getenv` | دالة |
| `آي_ماب_كلاينت_إعداد_ريفريش_وث_2_توكين` | `imapclient.config.refresh_oauth2_token` | دالة |
| `آي_ماب_كلاينت_تاريخ_ووقت_وتيل_بارس_إلى_تاريخ_ووقت` | `imapclient.datetime_util.parse_to_datetime` | دالة |
| `آي_ماب_كلاينت_تاريخ_ووقت_وتيل_تاريخ_ووقت_إلى_ناتيف` | `imapclient.datetime_util.datetime_to_native` | دالة |
| `آي_ماب_كلاينت_تاريخ_ووقت_وتيل_تاريخ_ووقت_إلى_ينتيرنالدات` | `imapclient.datetime_util.datetime_to_INTERNALDATE` | دالة |
| `آي_ماب_كلاينت_تاريخ_ووقت_وتيل_فورمات_كريتيريا_تاريخ` | `imapclient.datetime_util.format_criteria_date` | دالة |
| `آي_ماب_كلاينت_تلس_IMAP4_TLS` | `imapclient.tls.IMAP4_TLS` | دالة |
| `آي_ماب_كلاينت_تلس_إنشاء_افتراضي_كونتيكست` | `imapclient.tls.create_default_context` | دالة |
| `آي_ماب_كلاينت_تلس_وراب_سوكيت` | `imapclient.tls.wrap_socket` | دالة |
| `آي_ماب_كلاينت_تيستابل_يمابكلينت_تيستابل_IMAP_كلينت` | `imapclient.testable_imapclient.TestableIMAPClient` | دالة |
| `آي_ماب_كلاينت_تيستابل_يمابكلينت_موك_IMAP_4` | `imapclient.testable_imapclient.MockIMAP4` | دالة |
| `آي_ماب_كلاينت_تيستابل_يمابكلينت_موك_IMAP_4_سيند` | `imapclient.testable_imapclient.MockIMAP4.send` | دالة |
| `آي_ماب_كلاينت_ثابت_وفسيت_ثابت_وفسيت` | `imapclient.fixed_offset.FixedOffset` | دالة |
| `آي_ماب_كلاينت_ثابت_وفسيت_ثابت_وفسيت_تزنام` | `imapclient.fixed_offset.FixedOffset.tzname` | دالة |
| `آي_ماب_كلاينت_ثابت_وفسيت_ثابت_وفسيت_دست` | `imapclient.fixed_offset.FixedOffset.dst` | دالة |
| `آي_ماب_كلاينت_ثابت_وفسيت_ثابت_وفسيت_فور_سيستيم` | `imapclient.fixed_offset.FixedOffset.for_system` | دالة |
| `آي_ماب_كلاينت_ثابت_وفسيت_ثابت_وفسيت_وتكوفسيت` | `imapclient.fixed_offset.FixedOffset.utcoffset` | دالة |
| `آي_ماب_كلاينت_ريسبونس_أنواع_ادريس` | `imapclient.response_types.Address` | دالة |
| `آي_ماب_كلاينت_ريسبونس_أنواع_بودي_بيانات` | `imapclient.response_types.BodyData` | دالة |
| `آي_ماب_كلاينت_ريسبونس_أنواع_بودي_بيانات_إنشاء` | `imapclient.response_types.BodyData.create` | دالة |
| `آي_ماب_كلاينت_ريسبونس_أنواع_سيرتش_يدس` | `imapclient.response_types.SearchIds` | دالة |
| `آي_ماب_كلاينت_ريسبونس_أنواع_ينفيلوب` | `imapclient.response_types.Envelope` | دالة |
| `آي_ماب_كلاينت_ريسبونس_بارسير_اتوم` | `imapclient.response_parser.atom` | دالة |
| `آي_ماب_كلاينت_ريسبونس_بارسير_بارس_ريسبونس` | `imapclient.response_parser.parse_response` | دالة |
| `آي_ماب_كلاينت_ريسبونس_بارسير_بارس_صف` | `imapclient.response_parser.parse_tuple` | دالة |
| `آي_ماب_كلاينت_ريسبونس_بارسير_بارس_فيتش_ريسبونس` | `imapclient.response_parser.parse_fetch_response` | دالة |
| `آي_ماب_كلاينت_ريسبونس_بارسير_بارس_ميساج_قائمة` | `imapclient.response_parser.parse_message_list` | دالة |
| `آي_ماب_كلاينت_ريسبونس_بارسير_جين_بارسيد_ريسبونس` | `imapclient.response_parser.gen_parsed_response` | دالة |
| `آي_ماب_كلاينت_ريسبونس_ليكسير_بوشابل_مكرر` | `imapclient.response_lexer.PushableIterator` | دالة |
| `آي_ماب_كلاينت_ريسبونس_ليكسير_بوشابل_مكرر_التالي` | `imapclient.response_lexer.PushableIterator.next` | دالة |
| `آي_ماب_كلاينت_ريسبونس_ليكسير_بوشابل_مكرر_بوش` | `imapclient.response_lexer.PushableIterator.push` | دالة |
| `آي_ماب_كلاينت_ريسبونس_ليكسير_توكين_ساورك` | `imapclient.response_lexer.TokenSource` | دالة |
| `آي_ماب_كلاينت_ريسبونس_ليكسير_ليتيرال_هاندلينج_تكرار` | `imapclient.response_lexer.LiteralHandlingIter` | دالة |
| `آي_ماب_كلاينت_ريسبونس_ليكسير_ليكسير` | `imapclient.response_lexer.Lexer` | دالة |
| `آي_ماب_كلاينت_ريسبونس_ليكسير_ليكسير_اقرأ_توكين_تدفق` | `imapclient.response_lexer.Lexer.read_token_stream` | دالة |
| `آي_ماب_كلاينت_ريسبونس_ليكسير_ليكسير_اقرأ_ونتيل` | `imapclient.response_lexer.Lexer.read_until` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_إنشاء_ويد_تيست_كلاس` | `imapclient.livetest.createUidTestClass` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_ارجف_خطأ` | `imapclient.livetest.argv_error` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_بارس_ارجف` | `imapclient.livetest.parse_argv` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_بروب_هوست` | `imapclient.livetest.probe_host` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال` | `imapclient.livetest.TestGeneral` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_التيرناتيس` | `imapclient.livetest.TestGeneral.test_alternates` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_جميل_كسليست` | `imapclient.livetest.TestGeneral.test_gmail_xlist` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_رينام_فولدير` | `imapclient.livetest.TestGeneral.test_rename_folder` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_ستاتوس` | `imapclient.livetest.TestGeneral.test_status` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_سوبسكريبتيونس` | `imapclient.livetest.TestGeneral.test_subscriptions` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_سيليكت_اقرأ_فقط` | `imapclient.livetest.TestGeneral.test_select_read_only` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_سيليكت_اند_أغلق` | `imapclient.livetest.TestGeneral.test_select_and_close` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_فولديرس` | `imapclient.livetest.TestGeneral.test_folders` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_قائمة_فولديرس` | `imapclient.livetest.TestGeneral.test_list_folders` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_كابابيليتيس` | `imapclient.livetest.TestGeneral.test_capabilities` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_كسليست` | `imapclient.livetest.TestGeneral.test_xlist` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_ناميسباك` | `imapclient.livetest.TestGeneral.test_namespace` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_نوب` | `imapclient.livetest.TestGeneral.test_noop` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_ونسيليكت_فولدير` | `imapclient.livetest.TestGeneral.test_unselect_folder` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_يدل` | `imapclient.livetest.TestGeneral.test_idle` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_شغّل_فولدير_تيستس` | `imapclient.livetest.TestGeneral.run_folder_tests` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_سوكيت_مهلة` | `imapclient.livetest.TestSocketTimeout` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_سوكيت_مهلة_تير_دون` | `imapclient.livetest.TestSocketTimeout.tearDown` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_سوكيت_مهلة_تيست_سمال_اقرأ_مهلة_فيل` | `imapclient.livetest.TestSocketTimeout.test_small_read_timeout_fail` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_سوكيت_مهلة_تيست_سمال_كونيكتيون_مهلة_فيل` | `imapclient.livetest.TestSocketTimeout.test_small_connection_timeout_fail` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_تيست_سوكيت_مهلة_ضبط_وب` | `imapclient.livetest.TestSocketTimeout.setUp` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_كويت_لوجاوت` | `imapclient.livetest.quiet_logout` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_ميب_لوير` | `imapclient.livetest.maybe_lower` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_مين` | `imapclient.livetest.main` | دالة |
| `آي_ماب_كلاينت_ليفيتيست_هاف_ماتشينج_أنواع` | `imapclient.livetest.have_matching_types` | دالة |
| `آي_ماب_كلاينت_وتيل_إلى_بايتات` | `imapclient.util.to_bytes` | دالة |
| `آي_ماب_كلاينت_وتيل_إلى_ونيكود` | `imapclient.util.to_unicode` | دالة |
| `آي_ماب_كلاينت_وتيل_إلى_ينتس` | `imapclient.util.to_ints` | دالة |
| `آي_ماب_كلاينت_وتيل_اسيرت_يماب_بروتوكول` | `imapclient.util.assert_imap_protocol` | دالة |
| `آي_ماب_كلاينت_وتيل_مقطع` | `imapclient.util.chunk` | دالة |
| `آي_ماب_كلاينت_يكسيبتيونس_بروتوكول_خطأ` | `imapclient.exceptions.ProtocolError` | دالة |
| `آي_ماب_كلاينت_يكسيبتيونس_كابابيليتي_خطأ` | `imapclient.exceptions.CapabilityError` | دالة |
| `آي_ماب_كلاينت_يكسيبتيونس_لوجين_خطأ` | `imapclient.exceptions.LoginError` | دالة |
| `آي_ماب_كلاينت_يكسيبتيونس_يليجال_حالة_خطأ` | `imapclient.exceptions.IllegalStateError` | دالة |
| `آي_ماب_كلاينت_يكسيبتيونس_ينفاليد_كريتيريا_خطأ` | `imapclient.exceptions.InvalidCriteriaError` | دالة |
| `آي_ماب_كلاينت_يماب_4_IMAP_4_ويث_مهلة` | `imapclient.imap4.IMAP4WithTimeout` | دالة |
| `آي_ماب_كلاينت_يماب_وتف_7_أساس_64_وتف_7_ديكود` | `imapclient.imap_utf7.base64_utf7_decode` | دالة |
| `آي_ماب_كلاينت_يماب_وتف_7_أساس_64_وتف_7_ينكود` | `imapclient.imap_utf7.base64_utf7_encode` | دالة |
| `آي_ماب_كلاينت_يماب_وتف_7_ديكود` | `imapclient.imap_utf7.decode` | دالة |
| `آي_ماب_كلاينت_يماب_وتف_7_ينكود` | `imapclient.imap_utf7.encode` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت` | `imapclient.imapclient.IMAPClient` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_أضف_أعلام` | `imapclient.imapclient.IMAPClient.add_flags` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_أضف_جميل_لابيلس` | `imapclient.imapclient.IMAPClient.add_gmail_labels` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_أغلق_فولدير` | `imapclient.imapclient.IMAPClient.close_folder` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ألحق` | `imapclient.imapclient.IMAPClient.append` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_إنشاء_فولدير` | `imapclient.imapclient.IMAPClient.create_folder` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_احذف_أعلام` | `imapclient.imapclient.IMAPClient.remove_flags` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_احذف_جميل_لابيلس` | `imapclient.imapclient.IMAPClient.remove_gmail_labels` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_احذف_فولدير` | `imapclient.imapclient.IMAPClient.delete_folder` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_احذف_ميساجيس` | `imapclient.imapclient.IMAPClient.delete_messages` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_انسخ` | `imapclient.imapclient.IMAPClient.copy` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_بلين_لوجين` | `imapclient.imapclient.IMAPClient.plain_login` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ثريد` | `imapclient.imapclient.IMAPClient.thread` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_جد_سبيسيال_فولدير` | `imapclient.imapclient.IMAPClient.find_special_folder` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_جلب_أعلام` | `imapclient.imapclient.IMAPClient.get_flags` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_جلب_جميل_لابيلس` | `imapclient.imapclient.IMAPClient.get_gmail_labels` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_جلب_كوتا` | `imapclient.imapclient.IMAPClient.get_quota` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_جلب_كوتا_روت` | `imapclient.imapclient.IMAPClient.get_quota_root` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_جميل_سيرتش` | `imapclient.imapclient.IMAPClient.gmail_search` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_جيتاكل` | `imapclient.imapclient.IMAPClient.getacl` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_رتّب` | `imapclient.imapclient.IMAPClient.sort` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_رينام_فولدير` | `imapclient.imapclient.IMAPClient.rename_folder` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ساسل_لوجين` | `imapclient.imapclient.IMAPClient.sasl_login` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ستارتلس` | `imapclient.imapclient.IMAPClient.starttls` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_سوبسكريب_فولدير` | `imapclient.imapclient.IMAPClient.subscribe_folder` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_سوكيت` | `imapclient.imapclient.IMAPClient.socket` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_سيتاكل` | `imapclient.imapclient.IMAPClient.setacl` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_سيرتش` | `imapclient.imapclient.IMAPClient.search` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_سيليكت_فولدير` | `imapclient.imapclient.IMAPClient.select_folder` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_شوتدون` | `imapclient.imapclient.IMAPClient.shutdown` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ضبط_أعلام` | `imapclient.imapclient.IMAPClient.set_flags` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ضبط_جميل_لابيلس` | `imapclient.imapclient.IMAPClient.set_gmail_labels` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ضبط_كوتا` | `imapclient.imapclient.IMAPClient.set_quota` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_فولدير_ستاتوس` | `imapclient.imapclient.IMAPClient.folder_status` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_فولدير_يكسيستس` | `imapclient.imapclient.IMAPClient.folder_exists` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_فيتش` | `imapclient.imapclient.IMAPClient.fetch` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_قائمة_سوب_فولديرس` | `imapclient.imapclient.IMAPClient.list_sub_folders` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_قائمة_فولديرس` | `imapclient.imapclient.IMAPClient.list_folders` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_كابابيليتيس` | `imapclient.imapclient.IMAPClient.capabilities` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_كسليست_فولديرس` | `imapclient.imapclient.IMAPClient.xlist_folders` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_لوجاوت` | `imapclient.imapclient.IMAPClient.logout` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_لوجين` | `imapclient.imapclient.IMAPClient.login` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_موف` | `imapclient.imapclient.IMAPClient.move` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_مولتيابيند` | `imapclient.imapclient.IMAPClient.multiappend` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ناميسباك` | `imapclient.imapclient.IMAPClient.namespace` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_نوب` | `imapclient.imapclient.IMAPClient.noop` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_وث_2_لوجين` | `imapclient.imapclient.IMAPClient.oauth2_login` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_وثبيرير_لوجين` | `imapclient.imapclient.IMAPClient.oauthbearer_login` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ونسوبسكريب_فولدير` | `imapclient.imapclient.IMAPClient.unsubscribe_folder` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ونسيليكت_فولدير` | `imapclient.imapclient.IMAPClient.unselect_folder` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ويد_يكسبونج` | `imapclient.imapclient.IMAPClient.uid_expunge` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_يد` | `imapclient.imapclient.IMAPClient.id_` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_يدل` | `imapclient.imapclient.IMAPClient.idle` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_يدل_تشيك` | `imapclient.imapclient.IMAPClient.idle_check` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_يدل_دون` | `imapclient.imapclient.IMAPClient.idle_done` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_يكسبونج` | `imapclient.imapclient.IMAPClient.expunge` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_يملك_كابابيليتي` | `imapclient.imapclient.IMAPClient.has_capability` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ينابل` | `imapclient.imapclient.IMAPClient.enable` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMA_بليب_لوجير_ادابتير` | `imapclient.imapclient.IMAPlibLoggerAdapter` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_IMA_بليب_لوجير_ادابتير_بروسيس` | `imapclient.imapclient.IMAPlibLoggerAdapter.process` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_اربط_ميساج_يدس` | `imapclient.imapclient.join_message_ids` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_اس_أزواج` | `imapclient.imapclient.as_pairs` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_اس_تريبليتس` | `imapclient.imapclient.as_triplets` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_تسلسل_إلى_بارينستر` | `imapclient.imapclient.seq_to_parenstr` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_تسلسل_إلى_بارينستر_وبير` | `imapclient.imapclient.seq_to_parenstr_upper` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_ديبوج_ترونك` | `imapclient.imapclient.debug_trunc` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_ريكوير_كابابيليتي` | `imapclient.imapclient.require_capability` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_سوكيت_مهلة` | `imapclient.imapclient.SocketTimeout` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_كوتا` | `imapclient.imapclient.Quota` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_ليتيرال` | `imapclient.imapclient.literal` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_ميلبوكس_كوتا_روتس` | `imapclient.imapclient.MailboxQuotaRoots` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_ناميسباك` | `imapclient.imapclient.Namespace` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_نورماليس_نص_قائمة` | `imapclient.imapclient.normalise_text_list` | دالة |
| `آي_ماب_كلاينت_يمابكلينت_وتف_7_ديكود_تسلسل` | `imapclient.imapclient.utf7_decode_sequence` | دالة |
| `آي_ماب_كلاينت_ينتيراكت_كوماند_سطر` | `imapclient.interact.command_line` | دالة |
| `آي_ماب_كلاينت_ينتيراكت_مين` | `imapclient.interact.main` | دالة |
| `آي_ماب_كلاينت_DRAFT` | `imapclient.DRAFT` | ثابت |
| `آي_ماب_كلاينت_SEEN` | `imapclient.SEEN` | ثابت |
| `آي_ماب_كلاينت_إعداد_TYPE_تشيكينج` | `imapclient.config.TYPE_CHECKING` | ثابت |
| `آي_ماب_كلاينت_انسويريد` | `imapclient.ANSWERED` | ثابت |
| `آي_ماب_كلاينت_ديليتيد` | `imapclient.DELETED` | ثابت |
| `آي_ماب_كلاينت_ريسبونس_أنواع_TYPE_تشيكينج` | `imapclient.response_types.TYPE_CHECKING` | ثابت |
| `آي_ماب_كلاينت_ريسبونس_بارسير_TYPE_تشيكينج` | `imapclient.response_parser.TYPE_CHECKING` | ثابت |
| `آي_ماب_كلاينت_ريسبونس_ليكسير_CLOSE_سكوار` | `imapclient.response_lexer.CLOSE_SQUARE` | ثابت |
| `آي_ماب_كلاينت_ريسبونس_ليكسير_OPEN_سكوار` | `imapclient.response_lexer.OPEN_SQUARE` | ثابت |
| `آي_ماب_كلاينت_ريسبونس_ليكسير_TYPE_تشيكينج` | `imapclient.response_lexer.TYPE_CHECKING` | ثابت |
| `آي_ماب_كلاينت_ريسبونس_ليكسير_باكسلاش` | `imapclient.response_lexer.BACKSLASH` | ثابت |
| `آي_ماب_كلاينت_ريسبونس_ليكسير_داوبل_QUOTE` | `imapclient.response_lexer.DOUBLE_QUOTE` | ثابت |
| `آي_ماب_كلاينت_ريسينت` | `imapclient.RECENT` | ثابت |
| `آي_ماب_كلاينت_فلاجيد` | `imapclient.FLAGGED` | ثابت |
| `آي_ماب_كلاينت_ليفيتيست_MICRO` | `imapclient.livetest.MICRO` | ثابت |
| `آي_ماب_كلاينت_ليفيتيست_SMILE` | `imapclient.livetest.SMILE` | ثابت |
| `آي_ماب_كلاينت_ليفيتيست_SMILE_ميساج` | `imapclient.livetest.SMILE_MESSAGE` | ثابت |
| `آي_ماب_كلاينت_ليفيتيست_ديليتيد` | `imapclient.livetest.DELETED` | ثابت |
| `آي_ماب_كلاينت_ليفيتيست_ريسينت` | `imapclient.livetest.RECENT` | ثابت |
| `آي_ماب_كلاينت_ليفيتيست_سيمبل_ميساج` | `imapclient.livetest.SIMPLE_MESSAGE` | ثابت |
| `آي_ماب_كلاينت_ليفيتيست_مولتيبارت_ميساج` | `imapclient.livetest.MULTIPART_MESSAGE` | ثابت |
| `آي_ماب_كلاينت_يماب_وتف_7_DASH_ORD` | `imapclient.imap_utf7.DASH_ORD` | ثابت |
| `آي_ماب_كلاينت_يماب_وتف_7_امبيرساند_ORD` | `imapclient.imap_utf7.AMPERSAND_ORD` | ثابت |
| `آي_ماب_كلاينت_يمابكلينت_ALL` | `imapclient.imapclient.ALL` | ثابت |
| `آي_ماب_كلاينت_يمابكلينت_DRAFT` | `imapclient.imapclient.DRAFT` | ثابت |
| `آي_ماب_كلاينت_يمابكلينت_JUNK` | `imapclient.imapclient.JUNK` | ثابت |
| `آي_ماب_كلاينت_يمابكلينت_POLL_سوبورت` | `imapclient.imapclient.POLL_SUPPORT` | ثابت |
| `آي_ماب_كلاينت_يمابكلينت_SEEN` | `imapclient.imapclient.SEEN` | ثابت |
| `آي_ماب_كلاينت_يمابكلينت_SENT` | `imapclient.imapclient.SENT` | ثابت |
| `آي_ماب_كلاينت_يمابكلينت_TRASH` | `imapclient.imapclient.TRASH` | ثابت |
| `آي_ماب_كلاينت_يمابكلينت_ارتشيف` | `imapclient.imapclient.ARCHIVE` | ثابت |
| `آي_ماب_كلاينت_يمابكلينت_انسويريد` | `imapclient.imapclient.ANSWERED` | ثابت |
| `آي_ماب_كلاينت_يمابكلينت_درافتس` | `imapclient.imapclient.DRAFTS` | ثابت |
| `آي_ماب_كلاينت_يمابكلينت_ديليتيد` | `imapclient.imapclient.DELETED` | ثابت |
| `آي_ماب_كلاينت_يمابكلينت_ريسينت` | `imapclient.imapclient.RECENT` | ثابت |
| `آي_ماب_كلاينت_يمابكلينت_فلاجيد` | `imapclient.imapclient.FLAGGED` | ثابت |
