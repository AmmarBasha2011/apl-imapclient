"""مولّد تلقائياً — مكتبة imapclient لـ APL.

عميل IMAP.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية imapclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMAPCLIENT_FUNCS = {
    "آي_ماب_كلاينت_إعداد_إنشاء_كلينت_فروم_إعداد": "imapclient.config.create_client_from_config",
    "آي_ماب_كلاينت_إعداد_بارس_إعداد_ملف": "imapclient.config.parse_config_file",
    "آي_ماب_كلاينت_إعداد_جلب_إعداد_ديفاولتس": "imapclient.config.get_config_defaults",
    "آي_ماب_كلاينت_إعداد_جلب_نص_إعداد_ديفاولتس": "imapclient.config.get_string_config_defaults",
    "آي_ماب_كلاينت_إعداد_جلب_وث_2_توكين": "imapclient.config.get_oauth2_token",
    "آي_ماب_كلاينت_إعداد_جيتينف": "imapclient.config.getenv",
    "آي_ماب_كلاينت_إعداد_ريفريش_وث_2_توكين": "imapclient.config.refresh_oauth2_token",
    "آي_ماب_كلاينت_تاريخ_ووقت_وتيل_بارس_إلى_تاريخ_ووقت": "imapclient.datetime_util.parse_to_datetime",
    "آي_ماب_كلاينت_تاريخ_ووقت_وتيل_تاريخ_ووقت_إلى_ناتيف": "imapclient.datetime_util.datetime_to_native",
    "آي_ماب_كلاينت_تاريخ_ووقت_وتيل_تاريخ_ووقت_إلى_ينتيرنالدات": "imapclient.datetime_util.datetime_to_INTERNALDATE",
    "آي_ماب_كلاينت_تاريخ_ووقت_وتيل_فورمات_كريتيريا_تاريخ": "imapclient.datetime_util.format_criteria_date",
    "آي_ماب_كلاينت_تلس_IMAP4_TLS": "imapclient.tls.IMAP4_TLS",
    "آي_ماب_كلاينت_تلس_إنشاء_افتراضي_كونتيكست": "imapclient.tls.create_default_context",
    "آي_ماب_كلاينت_تلس_وراب_سوكيت": "imapclient.tls.wrap_socket",
    "آي_ماب_كلاينت_تيستابل_يمابكلينت_تيستابل_IMAP_كلينت": "imapclient.testable_imapclient.TestableIMAPClient",
    "آي_ماب_كلاينت_تيستابل_يمابكلينت_موك_IMAP_4": "imapclient.testable_imapclient.MockIMAP4",
    "آي_ماب_كلاينت_تيستابل_يمابكلينت_موك_IMAP_4_سيند": "imapclient.testable_imapclient.MockIMAP4.send",
    "آي_ماب_كلاينت_ثابت_وفسيت_ثابت_وفسيت": "imapclient.fixed_offset.FixedOffset",
    "آي_ماب_كلاينت_ثابت_وفسيت_ثابت_وفسيت_تزنام": "imapclient.fixed_offset.FixedOffset.tzname",
    "آي_ماب_كلاينت_ثابت_وفسيت_ثابت_وفسيت_دست": "imapclient.fixed_offset.FixedOffset.dst",
    "آي_ماب_كلاينت_ثابت_وفسيت_ثابت_وفسيت_فور_سيستيم": "imapclient.fixed_offset.FixedOffset.for_system",
    "آي_ماب_كلاينت_ثابت_وفسيت_ثابت_وفسيت_وتكوفسيت": "imapclient.fixed_offset.FixedOffset.utcoffset",
    "آي_ماب_كلاينت_ريسبونس_أنواع_ادريس": "imapclient.response_types.Address",
    "آي_ماب_كلاينت_ريسبونس_أنواع_بودي_بيانات": "imapclient.response_types.BodyData",
    "آي_ماب_كلاينت_ريسبونس_أنواع_بودي_بيانات_إنشاء": "imapclient.response_types.BodyData.create",
    "آي_ماب_كلاينت_ريسبونس_أنواع_سيرتش_يدس": "imapclient.response_types.SearchIds",
    "آي_ماب_كلاينت_ريسبونس_أنواع_ينفيلوب": "imapclient.response_types.Envelope",
    "آي_ماب_كلاينت_ريسبونس_بارسير_اتوم": "imapclient.response_parser.atom",
    "آي_ماب_كلاينت_ريسبونس_بارسير_بارس_ريسبونس": "imapclient.response_parser.parse_response",
    "آي_ماب_كلاينت_ريسبونس_بارسير_بارس_صف": "imapclient.response_parser.parse_tuple",
    "آي_ماب_كلاينت_ريسبونس_بارسير_بارس_فيتش_ريسبونس": "imapclient.response_parser.parse_fetch_response",
    "آي_ماب_كلاينت_ريسبونس_بارسير_بارس_ميساج_قائمة": "imapclient.response_parser.parse_message_list",
    "آي_ماب_كلاينت_ريسبونس_بارسير_جين_بارسيد_ريسبونس": "imapclient.response_parser.gen_parsed_response",
    "آي_ماب_كلاينت_ريسبونس_ليكسير_بوشابل_مكرر": "imapclient.response_lexer.PushableIterator",
    "آي_ماب_كلاينت_ريسبونس_ليكسير_بوشابل_مكرر_التالي": "imapclient.response_lexer.PushableIterator.next",
    "آي_ماب_كلاينت_ريسبونس_ليكسير_بوشابل_مكرر_بوش": "imapclient.response_lexer.PushableIterator.push",
    "آي_ماب_كلاينت_ريسبونس_ليكسير_توكين_ساورك": "imapclient.response_lexer.TokenSource",
    "آي_ماب_كلاينت_ريسبونس_ليكسير_ليتيرال_هاندلينج_تكرار": "imapclient.response_lexer.LiteralHandlingIter",
    "آي_ماب_كلاينت_ريسبونس_ليكسير_ليكسير": "imapclient.response_lexer.Lexer",
    "آي_ماب_كلاينت_ريسبونس_ليكسير_ليكسير_اقرأ_توكين_تدفق": "imapclient.response_lexer.Lexer.read_token_stream",
    "آي_ماب_كلاينت_ريسبونس_ليكسير_ليكسير_اقرأ_ونتيل": "imapclient.response_lexer.Lexer.read_until",
    "آي_ماب_كلاينت_ليفيتيست_إنشاء_ويد_تيست_كلاس": "imapclient.livetest.createUidTestClass",
    "آي_ماب_كلاينت_ليفيتيست_ارجف_خطأ": "imapclient.livetest.argv_error",
    "آي_ماب_كلاينت_ليفيتيست_بارس_ارجف": "imapclient.livetest.parse_argv",
    "آي_ماب_كلاينت_ليفيتيست_بروب_هوست": "imapclient.livetest.probe_host",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال": "imapclient.livetest.TestGeneral",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_التيرناتيس": "imapclient.livetest.TestGeneral.test_alternates",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_جميل_كسليست": "imapclient.livetest.TestGeneral.test_gmail_xlist",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_رينام_فولدير": "imapclient.livetest.TestGeneral.test_rename_folder",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_ستاتوس": "imapclient.livetest.TestGeneral.test_status",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_سوبسكريبتيونس": "imapclient.livetest.TestGeneral.test_subscriptions",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_سيليكت_اقرأ_فقط": "imapclient.livetest.TestGeneral.test_select_read_only",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_سيليكت_اند_أغلق": "imapclient.livetest.TestGeneral.test_select_and_close",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_فولديرس": "imapclient.livetest.TestGeneral.test_folders",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_قائمة_فولديرس": "imapclient.livetest.TestGeneral.test_list_folders",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_كابابيليتيس": "imapclient.livetest.TestGeneral.test_capabilities",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_كسليست": "imapclient.livetest.TestGeneral.test_xlist",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_ناميسباك": "imapclient.livetest.TestGeneral.test_namespace",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_نوب": "imapclient.livetest.TestGeneral.test_noop",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_ونسيليكت_فولدير": "imapclient.livetest.TestGeneral.test_unselect_folder",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_تيست_يدل": "imapclient.livetest.TestGeneral.test_idle",
    "آي_ماب_كلاينت_ليفيتيست_تيست_جينيرال_شغّل_فولدير_تيستس": "imapclient.livetest.TestGeneral.run_folder_tests",
    "آي_ماب_كلاينت_ليفيتيست_تيست_سوكيت_مهلة": "imapclient.livetest.TestSocketTimeout",
    "آي_ماب_كلاينت_ليفيتيست_تيست_سوكيت_مهلة_تير_دون": "imapclient.livetest.TestSocketTimeout.tearDown",
    "آي_ماب_كلاينت_ليفيتيست_تيست_سوكيت_مهلة_تيست_سمال_اقرأ_مهلة_فيل": "imapclient.livetest.TestSocketTimeout.test_small_read_timeout_fail",
    "آي_ماب_كلاينت_ليفيتيست_تيست_سوكيت_مهلة_تيست_سمال_كونيكتيون_مهلة_فيل": "imapclient.livetest.TestSocketTimeout.test_small_connection_timeout_fail",
    "آي_ماب_كلاينت_ليفيتيست_تيست_سوكيت_مهلة_ضبط_وب": "imapclient.livetest.TestSocketTimeout.setUp",
    "آي_ماب_كلاينت_ليفيتيست_كويت_لوجاوت": "imapclient.livetest.quiet_logout",
    "آي_ماب_كلاينت_ليفيتيست_ميب_لوير": "imapclient.livetest.maybe_lower",
    "آي_ماب_كلاينت_ليفيتيست_مين": "imapclient.livetest.main",
    "آي_ماب_كلاينت_ليفيتيست_هاف_ماتشينج_أنواع": "imapclient.livetest.have_matching_types",
    "آي_ماب_كلاينت_وتيل_إلى_بايتات": "imapclient.util.to_bytes",
    "آي_ماب_كلاينت_وتيل_إلى_ونيكود": "imapclient.util.to_unicode",
    "آي_ماب_كلاينت_وتيل_إلى_ينتس": "imapclient.util.to_ints",
    "آي_ماب_كلاينت_وتيل_اسيرت_يماب_بروتوكول": "imapclient.util.assert_imap_protocol",
    "آي_ماب_كلاينت_وتيل_مقطع": "imapclient.util.chunk",
    "آي_ماب_كلاينت_يكسيبتيونس_بروتوكول_خطأ": "imapclient.exceptions.ProtocolError",
    "آي_ماب_كلاينت_يكسيبتيونس_كابابيليتي_خطأ": "imapclient.exceptions.CapabilityError",
    "آي_ماب_كلاينت_يكسيبتيونس_لوجين_خطأ": "imapclient.exceptions.LoginError",
    "آي_ماب_كلاينت_يكسيبتيونس_يليجال_حالة_خطأ": "imapclient.exceptions.IllegalStateError",
    "آي_ماب_كلاينت_يكسيبتيونس_ينفاليد_كريتيريا_خطأ": "imapclient.exceptions.InvalidCriteriaError",
    "آي_ماب_كلاينت_يماب_4_IMAP_4_ويث_مهلة": "imapclient.imap4.IMAP4WithTimeout",
    "آي_ماب_كلاينت_يماب_وتف_7_أساس_64_وتف_7_ديكود": "imapclient.imap_utf7.base64_utf7_decode",
    "آي_ماب_كلاينت_يماب_وتف_7_أساس_64_وتف_7_ينكود": "imapclient.imap_utf7.base64_utf7_encode",
    "آي_ماب_كلاينت_يماب_وتف_7_ديكود": "imapclient.imap_utf7.decode",
    "آي_ماب_كلاينت_يماب_وتف_7_ينكود": "imapclient.imap_utf7.encode",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت": "imapclient.imapclient.IMAPClient",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_أضف_أعلام": "imapclient.imapclient.IMAPClient.add_flags",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_أضف_جميل_لابيلس": "imapclient.imapclient.IMAPClient.add_gmail_labels",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_أغلق_فولدير": "imapclient.imapclient.IMAPClient.close_folder",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ألحق": "imapclient.imapclient.IMAPClient.append",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_إنشاء_فولدير": "imapclient.imapclient.IMAPClient.create_folder",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_احذف_أعلام": "imapclient.imapclient.IMAPClient.remove_flags",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_احذف_جميل_لابيلس": "imapclient.imapclient.IMAPClient.remove_gmail_labels",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_احذف_فولدير": "imapclient.imapclient.IMAPClient.delete_folder",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_احذف_ميساجيس": "imapclient.imapclient.IMAPClient.delete_messages",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_انسخ": "imapclient.imapclient.IMAPClient.copy",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_بلين_لوجين": "imapclient.imapclient.IMAPClient.plain_login",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ثريد": "imapclient.imapclient.IMAPClient.thread",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_جد_سبيسيال_فولدير": "imapclient.imapclient.IMAPClient.find_special_folder",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_جلب_أعلام": "imapclient.imapclient.IMAPClient.get_flags",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_جلب_جميل_لابيلس": "imapclient.imapclient.IMAPClient.get_gmail_labels",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_جلب_كوتا": "imapclient.imapclient.IMAPClient.get_quota",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_جلب_كوتا_روت": "imapclient.imapclient.IMAPClient.get_quota_root",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_جميل_سيرتش": "imapclient.imapclient.IMAPClient.gmail_search",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_جيتاكل": "imapclient.imapclient.IMAPClient.getacl",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_رتّب": "imapclient.imapclient.IMAPClient.sort",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_رينام_فولدير": "imapclient.imapclient.IMAPClient.rename_folder",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ساسل_لوجين": "imapclient.imapclient.IMAPClient.sasl_login",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ستارتلس": "imapclient.imapclient.IMAPClient.starttls",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_سوبسكريب_فولدير": "imapclient.imapclient.IMAPClient.subscribe_folder",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_سوكيت": "imapclient.imapclient.IMAPClient.socket",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_سيتاكل": "imapclient.imapclient.IMAPClient.setacl",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_سيرتش": "imapclient.imapclient.IMAPClient.search",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_سيليكت_فولدير": "imapclient.imapclient.IMAPClient.select_folder",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_شوتدون": "imapclient.imapclient.IMAPClient.shutdown",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ضبط_أعلام": "imapclient.imapclient.IMAPClient.set_flags",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ضبط_جميل_لابيلس": "imapclient.imapclient.IMAPClient.set_gmail_labels",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ضبط_كوتا": "imapclient.imapclient.IMAPClient.set_quota",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_فولدير_ستاتوس": "imapclient.imapclient.IMAPClient.folder_status",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_فولدير_يكسيستس": "imapclient.imapclient.IMAPClient.folder_exists",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_فيتش": "imapclient.imapclient.IMAPClient.fetch",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_قائمة_سوب_فولديرس": "imapclient.imapclient.IMAPClient.list_sub_folders",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_قائمة_فولديرس": "imapclient.imapclient.IMAPClient.list_folders",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_كابابيليتيس": "imapclient.imapclient.IMAPClient.capabilities",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_كسليست_فولديرس": "imapclient.imapclient.IMAPClient.xlist_folders",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_لوجاوت": "imapclient.imapclient.IMAPClient.logout",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_لوجين": "imapclient.imapclient.IMAPClient.login",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_موف": "imapclient.imapclient.IMAPClient.move",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_مولتيابيند": "imapclient.imapclient.IMAPClient.multiappend",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ناميسباك": "imapclient.imapclient.IMAPClient.namespace",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_نوب": "imapclient.imapclient.IMAPClient.noop",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_وث_2_لوجين": "imapclient.imapclient.IMAPClient.oauth2_login",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_وثبيرير_لوجين": "imapclient.imapclient.IMAPClient.oauthbearer_login",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ونسوبسكريب_فولدير": "imapclient.imapclient.IMAPClient.unsubscribe_folder",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ونسيليكت_فولدير": "imapclient.imapclient.IMAPClient.unselect_folder",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ويد_يكسبونج": "imapclient.imapclient.IMAPClient.uid_expunge",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_يد": "imapclient.imapclient.IMAPClient.id_",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_يدل": "imapclient.imapclient.IMAPClient.idle",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_يدل_تشيك": "imapclient.imapclient.IMAPClient.idle_check",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_يدل_دون": "imapclient.imapclient.IMAPClient.idle_done",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_يكسبونج": "imapclient.imapclient.IMAPClient.expunge",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_يملك_كابابيليتي": "imapclient.imapclient.IMAPClient.has_capability",
    "آي_ماب_كلاينت_يمابكلينت_IMAP_كلينت_ينابل": "imapclient.imapclient.IMAPClient.enable",
    "آي_ماب_كلاينت_يمابكلينت_IMA_بليب_لوجير_ادابتير": "imapclient.imapclient.IMAPlibLoggerAdapter",
    "آي_ماب_كلاينت_يمابكلينت_IMA_بليب_لوجير_ادابتير_بروسيس": "imapclient.imapclient.IMAPlibLoggerAdapter.process",
    "آي_ماب_كلاينت_يمابكلينت_اربط_ميساج_يدس": "imapclient.imapclient.join_message_ids",
    "آي_ماب_كلاينت_يمابكلينت_اس_أزواج": "imapclient.imapclient.as_pairs",
    "آي_ماب_كلاينت_يمابكلينت_اس_تريبليتس": "imapclient.imapclient.as_triplets",
    "آي_ماب_كلاينت_يمابكلينت_تسلسل_إلى_بارينستر": "imapclient.imapclient.seq_to_parenstr",
    "آي_ماب_كلاينت_يمابكلينت_تسلسل_إلى_بارينستر_وبير": "imapclient.imapclient.seq_to_parenstr_upper",
    "آي_ماب_كلاينت_يمابكلينت_ديبوج_ترونك": "imapclient.imapclient.debug_trunc",
    "آي_ماب_كلاينت_يمابكلينت_ريكوير_كابابيليتي": "imapclient.imapclient.require_capability",
    "آي_ماب_كلاينت_يمابكلينت_سوكيت_مهلة": "imapclient.imapclient.SocketTimeout",
    "آي_ماب_كلاينت_يمابكلينت_كوتا": "imapclient.imapclient.Quota",
    "آي_ماب_كلاينت_يمابكلينت_ليتيرال": "imapclient.imapclient.literal",
    "آي_ماب_كلاينت_يمابكلينت_ميلبوكس_كوتا_روتس": "imapclient.imapclient.MailboxQuotaRoots",
    "آي_ماب_كلاينت_يمابكلينت_ناميسباك": "imapclient.imapclient.Namespace",
    "آي_ماب_كلاينت_يمابكلينت_نورماليس_نص_قائمة": "imapclient.imapclient.normalise_text_list",
    "آي_ماب_كلاينت_يمابكلينت_وتف_7_ديكود_تسلسل": "imapclient.imapclient.utf7_decode_sequence",
    "آي_ماب_كلاينت_ينتيراكت_كوماند_سطر": "imapclient.interact.command_line",
    "آي_ماب_كلاينت_ينتيراكت_مين": "imapclient.interact.main",
}

IMAPCLIENT_CONSTS = {
    "آي_ماب_كلاينت_DRAFT": "imapclient.DRAFT",
    "آي_ماب_كلاينت_SEEN": "imapclient.SEEN",
    "آي_ماب_كلاينت_إعداد_TYPE_تشيكينج": "imapclient.config.TYPE_CHECKING",
    "آي_ماب_كلاينت_انسويريد": "imapclient.ANSWERED",
    "آي_ماب_كلاينت_ديليتيد": "imapclient.DELETED",
    "آي_ماب_كلاينت_ريسبونس_أنواع_TYPE_تشيكينج": "imapclient.response_types.TYPE_CHECKING",
    "آي_ماب_كلاينت_ريسبونس_بارسير_TYPE_تشيكينج": "imapclient.response_parser.TYPE_CHECKING",
    "آي_ماب_كلاينت_ريسبونس_ليكسير_CLOSE_سكوار": "imapclient.response_lexer.CLOSE_SQUARE",
    "آي_ماب_كلاينت_ريسبونس_ليكسير_OPEN_سكوار": "imapclient.response_lexer.OPEN_SQUARE",
    "آي_ماب_كلاينت_ريسبونس_ليكسير_TYPE_تشيكينج": "imapclient.response_lexer.TYPE_CHECKING",
    "آي_ماب_كلاينت_ريسبونس_ليكسير_باكسلاش": "imapclient.response_lexer.BACKSLASH",
    "آي_ماب_كلاينت_ريسبونس_ليكسير_داوبل_QUOTE": "imapclient.response_lexer.DOUBLE_QUOTE",
    "آي_ماب_كلاينت_ريسينت": "imapclient.RECENT",
    "آي_ماب_كلاينت_فلاجيد": "imapclient.FLAGGED",
    "آي_ماب_كلاينت_ليفيتيست_MICRO": "imapclient.livetest.MICRO",
    "آي_ماب_كلاينت_ليفيتيست_SMILE": "imapclient.livetest.SMILE",
    "آي_ماب_كلاينت_ليفيتيست_SMILE_ميساج": "imapclient.livetest.SMILE_MESSAGE",
    "آي_ماب_كلاينت_ليفيتيست_ديليتيد": "imapclient.livetest.DELETED",
    "آي_ماب_كلاينت_ليفيتيست_ريسينت": "imapclient.livetest.RECENT",
    "آي_ماب_كلاينت_ليفيتيست_سيمبل_ميساج": "imapclient.livetest.SIMPLE_MESSAGE",
    "آي_ماب_كلاينت_ليفيتيست_مولتيبارت_ميساج": "imapclient.livetest.MULTIPART_MESSAGE",
    "آي_ماب_كلاينت_يماب_وتف_7_DASH_ORD": "imapclient.imap_utf7.DASH_ORD",
    "آي_ماب_كلاينت_يماب_وتف_7_امبيرساند_ORD": "imapclient.imap_utf7.AMPERSAND_ORD",
    "آي_ماب_كلاينت_يمابكلينت_ALL": "imapclient.imapclient.ALL",
    "آي_ماب_كلاينت_يمابكلينت_DRAFT": "imapclient.imapclient.DRAFT",
    "آي_ماب_كلاينت_يمابكلينت_JUNK": "imapclient.imapclient.JUNK",
    "آي_ماب_كلاينت_يمابكلينت_POLL_سوبورت": "imapclient.imapclient.POLL_SUPPORT",
    "آي_ماب_كلاينت_يمابكلينت_SEEN": "imapclient.imapclient.SEEN",
    "آي_ماب_كلاينت_يمابكلينت_SENT": "imapclient.imapclient.SENT",
    "آي_ماب_كلاينت_يمابكلينت_TRASH": "imapclient.imapclient.TRASH",
    "آي_ماب_كلاينت_يمابكلينت_ارتشيف": "imapclient.imapclient.ARCHIVE",
    "آي_ماب_كلاينت_يمابكلينت_انسويريد": "imapclient.imapclient.ANSWERED",
    "آي_ماب_كلاينت_يمابكلينت_درافتس": "imapclient.imapclient.DRAFTS",
    "آي_ماب_كلاينت_يمابكلينت_ديليتيد": "imapclient.imapclient.DELETED",
    "آي_ماب_كلاينت_يمابكلينت_ريسينت": "imapclient.imapclient.RECENT",
    "آي_ماب_كلاينت_يمابكلينت_فلاجيد": "imapclient.imapclient.FLAGGED",
}

IMPORT_MODULES = ['imapclient', 'imapclient.config', 'imapclient.datetime_util', 'imapclient.exceptions', 'imapclient.fixed_offset', 'imapclient.imap4', 'imapclient.imap_utf7', 'imapclient.imapclient', 'imapclient.interact', 'imapclient.livetest', 'imapclient.response_lexer', 'imapclient.response_parser', 'imapclient.response_types', 'imapclient.testable_imapclient', 'imapclient.tls', 'imapclient.util']
IMPORT_CHECK = r"(?<![\w.])(?:imapclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMAPCLIENT_HELP = [
    "# imapclient - عميل IMAP",
]

_IMAPCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _imapclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMAPCLIENT_CONSTS:
        return IMAPCLIENT_CONSTS[word]
    if word in IMAPCLIENT_FUNCS:
        return IMAPCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMAPCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMAPCLIENT_TOKEN.sub(_imapclient_replace, text)
