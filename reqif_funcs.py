"""مولّد تلقائياً — مكتبة reqif لـ APL.

مكتبة reqif للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية reqif، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REQIF_FUNCS = {
    "ريقيف_بارسير_ريق_IFZ_بارسير": "reqif.parser.ReqIFZParser",
    "ريقيف_بارسير_ريق_IFZ_بارسير_بارس": "reqif.parser.ReqIFZParser.parse",
    "ريقيف_بارسير_ريق_IF_بارسير": "reqif.parser.ReqIFParser",
    "ريقيف_بارسير_ريق_IF_بارسير_بارس": "reqif.parser.ReqIFParser.parse",
    "ريقيف_بارسير_ريق_IF_بارسير_بارس_فروم_نص": "reqif.parser.ReqIFParser.parse_from_string",
    "ريقيف_بارسيرس_اتريبوت_ديفينيتيون_بارسير_اتريبوت_ديفينيتيون_بارسير": "reqif.parsers.attribute_definition_parser.AttributeDefinitionParser",
    "ريقيف_بارسيرس_اتريبوت_ديفينيتيون_بارسير_اتريبوت_ديفينيتيون_بارسير_بارس_اتريبوت_ديفينيتيونس": "reqif.parsers.attribute_definition_parser.AttributeDefinitionParser.parse_attribute_definitions",
    "ريقيف_بارسيرس_اتريبوت_ديفينيتيون_بارسير_اتريبوت_ديفينيتيون_بارسير_بارس_كسهتمل_اتريبوت_ديفينيتيون": "reqif.parsers.attribute_definition_parser.AttributeDefinitionParser.parse_xhtml_attribute_definition",
    "ريقيف_بارسيرس_اتريبوت_ديفينيتيون_بارسير_اتريبوت_ديفينيتيون_بارسير_ونبارس_كسهتمل_اتريبوت_ديفينيتيون": "reqif.parsers.attribute_definition_parser.AttributeDefinitionParser.unparse_xhtml_attribute_definition",
    "ريقيف_بارسيرس_اتريبوت_قيمة_بارسير_اتريبوت_قيمة_بارسير": "reqif.parsers.attribute_value_parser.AttributeValueParser",
    "ريقيف_بارسيرس_اتريبوت_قيمة_بارسير_اتريبوت_قيمة_بارسير_بارس_اتريبوت_قيم": "reqif.parsers.attribute_value_parser.AttributeValueParser.parse_attribute_values",
    "ريقيف_بارسيرس_اتريبوت_قيمة_بارسير_اتريبوت_قيمة_بارسير_بارس_كسهتمل_اتريبوت_قيمة": "reqif.parsers.attribute_value_parser.AttributeValueParser.parse_xhtml_attribute_value",
    "ريقيف_بارسيرس_اتريبوت_قيمة_بارسير_اتريبوت_قيمة_بارسير_ونبارس_اتريبوت_قيم": "reqif.parsers.attribute_value_parser.AttributeValueParser.unparse_attribute_values",
    "ريقيف_بارسيرس_اتريبوت_قيمة_بارسير_اتريبوت_قيمة_بارسير_ونبارس_كسهتمل_اتريبوت_قيمة": "reqif.parsers.attribute_value_parser.AttributeValueParser.unparse_xhtml_attribute_value",
    "ريقيف_بارسيرس_التيرناتيف_يد_بارسير_التيرناتيف_ID_بارسير": "reqif.parsers.alternative_id_parser.AlternativeIDParser",
    "ريقيف_بارسيرس_التيرناتيف_يد_بارسير_التيرناتيف_ID_بارسير_بارس": "reqif.parsers.alternative_id_parser.AlternativeIDParser.parse",
    "ريقيف_بارسيرس_التيرناتيف_يد_بارسير_التيرناتيف_ID_بارسير_ونبارس": "reqif.parsers.alternative_id_parser.AlternativeIDParser.unparse",
    "ريقيف_بارسيرس_بيانات_نوع_بارسير_بيانات_نوع_بارسير": "reqif.parsers.data_type_parser.DataTypeParser",
    "ريقيف_بارسيرس_بيانات_نوع_بارسير_بيانات_نوع_بارسير_بارس": "reqif.parsers.data_type_parser.DataTypeParser.parse",
    "ريقيف_بارسيرس_بيانات_نوع_بارسير_بيانات_نوع_بارسير_ونبارس": "reqif.parsers.data_type_parser.DataTypeParser.unparse",
    "ريقيف_بارسيرس_ريلاتيون_جمّع_بارسير_ريق_IF_ريلاتيون_جمّع_بارسير": "reqif.parsers.relation_group_parser.ReqIFRelationGroupParser",
    "ريقيف_بارسيرس_ريلاتيون_جمّع_بارسير_ريق_IF_ريلاتيون_جمّع_بارسير_بارس": "reqif.parsers.relation_group_parser.ReqIFRelationGroupParser.parse",
    "ريقيف_بارسيرس_ريلاتيون_جمّع_بارسير_ريق_IF_ريلاتيون_جمّع_بارسير_ونبارس": "reqif.parsers.relation_group_parser.ReqIFRelationGroupParser.unparse",
    "ريقيف_بارسيرس_سبيسيفيكاتيون_بارسير_ريق_IF_سبيسيفيكاتيون_بارسير": "reqif.parsers.specification_parser.ReqIFSpecificationParser",
    "ريقيف_بارسيرس_سبيسيفيكاتيون_بارسير_ريق_IF_سبيسيفيكاتيون_بارسير_بارس": "reqif.parsers.specification_parser.ReqIFSpecificationParser.parse",
    "ريقيف_بارسيرس_سبيسيفيكاتيون_بارسير_ريق_IF_سبيسيفيكاتيون_بارسير_ونبارس": "reqif.parsers.specification_parser.ReqIFSpecificationParser.unparse",
    "ريقيف_بارسيرس_سبيك_ريلاتيون_بارسير_سبيك_ريلاتيون_بارسير": "reqif.parsers.spec_relation_parser.SpecRelationParser",
    "ريقيف_بارسيرس_سبيك_ريلاتيون_بارسير_سبيك_ريلاتيون_بارسير_بارس": "reqif.parsers.spec_relation_parser.SpecRelationParser.parse",
    "ريقيف_بارسيرس_سبيك_ريلاتيون_بارسير_سبيك_ريلاتيون_بارسير_ونبارس": "reqif.parsers.spec_relation_parser.SpecRelationParser.unparse",
    "ريقيف_بارسيرس_سبيك_هيرارتشي_بارسير_ريق_IF_سبيك_هيرارتشي_بارسير": "reqif.parsers.spec_hierarchy_parser.ReqIFSpecHierarchyParser",
    "ريقيف_بارسيرس_سبيك_هيرارتشي_بارسير_ريق_IF_سبيك_هيرارتشي_بارسير_بارس": "reqif.parsers.spec_hierarchy_parser.ReqIFSpecHierarchyParser.parse",
    "ريقيف_بارسيرس_سبيك_هيرارتشي_بارسير_ريق_IF_سبيك_هيرارتشي_بارسير_ونبارس": "reqif.parsers.spec_hierarchy_parser.ReqIFSpecHierarchyParser.unparse",
    "ريقيف_بارسيرس_سبيك_وبجيكت_بارسير_سبيك_وبجيكت_بارسير": "reqif.parsers.spec_object_parser.SpecObjectParser",
    "ريقيف_بارسيرس_سبيك_وبجيكت_بارسير_سبيك_وبجيكت_بارسير_بارس": "reqif.parsers.spec_object_parser.SpecObjectParser.parse",
    "ريقيف_بارسيرس_سبيك_وبجيكت_بارسير_سبيك_وبجيكت_بارسير_ونبارس": "reqif.parsers.spec_object_parser.SpecObjectParser.unparse",
    "ريقيف_بارسيرس_هيدير_بارسير_ريق_IF_هيدير_بارسير": "reqif.parsers.header_parser.ReqIFHeaderParser",
    "ريقيف_بارسيرس_هيدير_بارسير_ريق_IF_هيدير_بارسير_بارس": "reqif.parsers.header_parser.ReqIFHeaderParser.parse",
    "ريقيف_بارسيرس_هيدير_بارسير_ريق_IF_هيدير_بارسير_ونبارس": "reqif.parsers.header_parser.ReqIFHeaderParser.unparse",
    "ريقيف_بروجريس_تراك_بروجريس": "reqif.progress.track_progress",
    "ريقيف_بروجريس_سيزيد_يتيرابل": "reqif.progress.SizedIterable",
    "ريقيف_ريقيف_بوندل_ريق_IFZ_بوندل": "reqif.reqif_bundle.ReqIFZBundle",
    "ريقيف_ريقيف_بوندل_ريق_IF_بوندل": "reqif.reqif_bundle.ReqIFBundle",
    "ريقيف_ريقيف_بوندل_ريق_IF_بوندل_إنشاء_يمبتي": "reqif.reqif_bundle.ReqIFBundle.create_empty",
    "ريقيف_ريقيف_بوندل_ريق_IF_بوندل_جلب_سبيك_وبجيكت_بارينتس": "reqif.reqif_bundle.ReqIFBundle.get_spec_object_parents",
    "ريقيف_ريقيف_بوندل_ريق_IF_بوندل_جلب_سبيك_وبجيكت_حسب_ريف": "reqif.reqif_bundle.ReqIFBundle.get_spec_object_by_ref",
    "ريقيف_ريقيف_بوندل_ريق_IF_بوندل_جلب_سبيك_وبجيكت_نوع_حسب_ريف": "reqif.reqif_bundle.ReqIFBundle.get_spec_object_type_by_ref",
    "ريقيف_ريقيف_بوندل_ريق_IF_بوندل_كرر_سبيسيفيكاتيون_هيرارتشي": "reqif.reqif_bundle.ReqIFBundle.iterate_specification_hierarchy",
    "ريقيف_ريقيف_بوندل_ريق_IF_بوندل_كرر_سبيسيفيكاتيون_هيرارتشي_فور_كونفيرسيون": "reqif.reqif_bundle.ReqIFBundle.iterate_specification_hierarchy_for_conversion",
    "ريقيف_سبيسيفيكاتيون_مكرر_سبيسيفيكاتيون_مكرر": "reqif.specification_iterator.SpecificationIterator",
    "ريقيف_سبيسيفيكاتيون_مكرر_سبيسيفيكاتيون_مكرر_كرر_سبيسيفيكاتيون": "reqif.specification_iterator.SpecificationIterator.iterate_specification",
    "ريقيف_كلي_كلي_ارج_بارسير_إنشاء_ريقيف_ارجس_بارسير": "reqif.cli.cli_arg_parser.create_reqif_args_parser",
    "ريقيف_كلي_كلي_ارج_بارسير_انونيميز_كوماند_إعداد": "reqif.cli.cli_arg_parser.AnonimizeCommandConfig",
    "ريقيف_كلي_كلي_ارج_بارسير_باسثراوغ_كوماند_إعداد": "reqif.cli.cli_arg_parser.PassthroughCommandConfig",
    "ريقيف_كلي_كلي_ارج_بارسير_ريق_IF_ارجس_بارسير": "reqif.cli.cli_arg_parser.ReqIFArgsParser",
    "ريقيف_كلي_كلي_ارج_بارسير_ريق_IF_ارجس_بارسير_جلب_انونيميز_إعداد": "reqif.cli.cli_arg_parser.ReqIFArgsParser.get_anonymize_config",
    "ريقيف_كلي_كلي_ارج_بارسير_ريق_IF_ارجس_بارسير_جلب_باسثراوغ_إعداد": "reqif.cli.cli_arg_parser.ReqIFArgsParser.get_passthrough_config",
    "ريقيف_كلي_كلي_ارج_بارسير_ريق_IF_ارجس_بارسير_جلب_فاليدات_إعداد": "reqif.cli.cli_arg_parser.ReqIFArgsParser.get_validate_config",
    "ريقيف_كلي_كلي_ارج_بارسير_ريق_IF_ارجس_بارسير_جلب_فرّغ_إعداد": "reqif.cli.cli_arg_parser.ReqIFArgsParser.get_dump_config",
    "ريقيف_كلي_كلي_ارج_بارسير_ريق_IF_ارجس_بارسير_جلب_فورمات_إعداد": "reqif.cli.cli_arg_parser.ReqIFArgsParser.get_format_config",
    "ريقيف_كلي_كلي_ارج_بارسير_ريق_IF_ارجس_بارسير_جلب_كونفيرت_إعداد": "reqif.cli.cli_arg_parser.ReqIFArgsParser.get_convert_config",
    "ريقيف_كلي_كلي_ارج_بارسير_فاليدات_كوماند_إعداد": "reqif.cli.cli_arg_parser.ValidateCommandConfig",
    "ريقيف_كلي_كلي_ارج_بارسير_فرّغ_كوماند_إعداد": "reqif.cli.cli_arg_parser.DumpCommandConfig",
    "ريقيف_كلي_كلي_ارج_بارسير_فورمات_كوماند_إعداد": "reqif.cli.cli_arg_parser.FormatCommandConfig",
    "ريقيف_كلي_كلي_ارج_بارسير_كلي_ارجس_بارسير": "reqif.cli.cli_arg_parser.cli_args_parser",
    "ريقيف_كلي_كلي_ارج_بارسير_كونفيرت_كوماند_إعداد": "reqif.cli.cli_arg_parser.ConvertCommandConfig",
    "ريقيف_كلي_مين_مين": "reqif.cli.main.main",
    "ريقيف_كوماندس_انونيميز_انونيميز_انونيميز_كوماند": "reqif.commands.anonymize.anonymize.AnonymizeCommand",
    "ريقيف_كوماندس_انونيميز_انونيميز_انونيميز_كوماند_يكسيكوت": "reqif.commands.anonymize.anonymize.AnonymizeCommand.execute",
    "ريقيف_كوماندس_انونيميز_انونيميز_انونيميز_نص": "reqif.commands.anonymize.anonymize.anonymize_string",
    "ريقيف_كوماندس_باسثراوغ_باسثراوغ_باسثراوغ_كوماند": "reqif.commands.passthrough.passthrough.PassthroughCommand",
    "ريقيف_كوماندس_باسثراوغ_باسثراوغ_باسثراوغ_كوماند_يكسيكوت": "reqif.commands.passthrough.passthrough.PassthroughCommand.execute",
    "ريقيف_كوماندس_فاليدات_فاليدات_ريق_IF_خطأ_بوندل": "reqif.commands.validate.validate.ReqIFErrorBundle",
    "ريقيف_كوماندس_فاليدات_فاليدات_ريق_IF_خطأ_بوندل_يملك_أي_يرورس": "reqif.commands.validate.validate.ReqIFErrorBundle.has_any_errors",
    "ريقيف_كوماندس_فاليدات_فاليدات_فاليدات_كوماند": "reqif.commands.validate.validate.ValidateCommand",
    "ريقيف_كوماندس_فاليدات_فاليدات_فاليدات_كوماند_يكسيكوت": "reqif.commands.validate.validate.ValidateCommand.execute",
    "ريقيف_كوماندس_فرّغ_فرّغ_فرّغ_كوماند": "reqif.commands.dump.dump.DumpCommand",
    "ريقيف_كوماندس_فرّغ_فرّغ_فرّغ_كوماند_يكسيكوت": "reqif.commands.dump.dump.DumpCommand.execute",
    "ريقيف_كوماندس_فورمات_فورمات_فورمات_كوماند": "reqif.commands.format.format.FormatCommand",
    "ريقيف_كوماندس_فورمات_فورمات_فورمات_كوماند_يكسيكوت": "reqif.commands.format.format.FormatCommand.execute",
    "ريقيف_كوماندس_فيرسيون_فيرسيون_كوماند_فيرسيون_كوماند": "reqif.commands.version.version_command.VersionCommand",
    "ريقيف_كوماندس_فيرسيون_فيرسيون_كوماند_فيرسيون_كوماند_يكسيكوت": "reqif.commands.version.version_command.VersionCommand.execute",
    "ريقيف_موديلس_خطأ_هاندلينج_ريق_IFXML_بارسينج_خطأ": "reqif.models.error_handling.ReqIFXMLParsingError",
    "ريقيف_موديلس_خطأ_هاندلينج_ريق_IFXML_ستشيما_فاليداتيون_خطأ": "reqif.models.error_handling.ReqIFXMLSchemaValidationError",
    "ريقيف_موديلس_خطأ_هاندلينج_ريق_IFXML_ستشيما_فاليداتيون_خطأ_جلب_ديسكريبتيون": "reqif.models.error_handling.ReqIFXMLSchemaValidationError.get_description",
    "ريقيف_موديلس_خطأ_هاندلينج_ريق_IFZ_بارسينج_خطأ": "reqif.models.error_handling.ReqIFZParsingError",
    "ريقيف_موديلس_خطأ_هاندلينج_ريق_IF_جينيرال_سيمانتيك_خطأ": "reqif.models.error_handling.ReqIFGeneralSemanticError",
    "ريقيف_موديلس_خطأ_هاندلينج_ريق_IF_جينيرال_سيمانتيك_خطأ_جلب_ديسكريبتيون": "reqif.models.error_handling.ReqIFGeneralSemanticError.get_description",
    "ريقيف_موديلس_خطأ_هاندلينج_ريق_IF_سبيك_ريلاتيون_ميسينج_سبيك_وبجيكت_استثناء": "reqif.models.error_handling.ReqIFSpecRelationMissingSpecObjectException",
    "ريقيف_موديلس_خطأ_هاندلينج_ريق_IF_سبيك_ريلاتيون_ميسينج_سبيك_وبجيكت_استثناء_جلب_ديسكريبتيون": "reqif.models.error_handling.ReqIFSpecRelationMissingSpecObjectException.get_description",
    "ريقيف_موديلس_خطأ_هاندلينج_ريق_IF_سبيك_هيرارتشي_ميسينج_سبيك_وبجيكت_استثناء": "reqif.models.error_handling.ReqIFSpecHierarchyMissingSpecObjectException",
    "ريقيف_موديلس_خطأ_هاندلينج_ريق_IF_سبيك_هيرارتشي_ميسينج_سبيك_وبجيكت_استثناء_جلب_ديسكريبتيون": "reqif.models.error_handling.ReqIFSpecHierarchyMissingSpecObjectException.get_description",
    "ريقيف_موديلس_خطأ_هاندلينج_ريق_IF_ستشيما_خطأ": "reqif.models.error_handling.ReqIFSchemaError",
    "ريقيف_موديلس_خطأ_هاندلينج_ريق_IF_ستشيما_خطأ_جلب_ديسكريبتيون": "reqif.models.error_handling.ReqIFSchemaError.get_description",
    "ريقيف_موديلس_خطأ_هاندلينج_ريق_IF_سيمانتيك_خطأ": "reqif.models.error_handling.ReqIFSemanticError",
    "ريقيف_موديلس_خطأ_هاندلينج_ريق_IF_سيمانتيك_خطأ_جلب_ديسكريبتيون": "reqif.models.error_handling.ReqIFSemanticError.get_description",
    "ريقيف_موديلس_خطأ_هاندلينج_ريق_IF_ميسينج_تاج_استثناء": "reqif.models.error_handling.ReqIFMissingTagException",
    "ريقيف_موديلس_خطأ_هاندلينج_ريق_IF_ميسينج_تاج_استثناء_جلب_ديسكريبتيون": "reqif.models.error_handling.ReqIFMissingTagException.get_description",
    "ريقيف_موديلس_ريقيف_أنواع_سبيك_وبجيكت_اتريبوت_نوع": "reqif.models.reqif_types.SpecObjectAttributeType",
    "ريقيف_موديلس_ريقيف_أنواع_سبيك_وبجيكت_اتريبوت_نوع_جلب_اتريبوت_قيمة_تاج": "reqif.models.reqif_types.SpecObjectAttributeType.get_attribute_value_tag",
    "ريقيف_موديلس_ريقيف_أنواع_سبيك_وبجيكت_اتريبوت_نوع_جلب_ديفينيتيون_تاج": "reqif.models.reqif_types.SpecObjectAttributeType.get_definition_tag",
    "ريقيف_موديلس_ريقيف_أنواع_سبيك_وبجيكت_اتريبوت_نوع_جلب_سبيك_نوع_تاج": "reqif.models.reqif_types.SpecObjectAttributeType.get_spec_type_tag",
    "ريقيف_موديلس_ريقيف_بيانات_نوع_ريق_IF_بيانات_نوع_ديفينيتيون_XHTML": "reqif.models.reqif_data_type.ReqIFDataTypeDefinitionXHTML",
    "ريقيف_موديلس_ريقيف_بيانات_نوع_ريق_IF_بيانات_نوع_ديفينيتيون_بولين": "reqif.models.reqif_data_type.ReqIFDataTypeDefinitionBoolean",
    "ريقيف_موديلس_ريقيف_بيانات_نوع_ريق_IF_بيانات_نوع_ديفينيتيون_بولين_إنشاء": "reqif.models.reqif_data_type.ReqIFDataTypeDefinitionBoolean.create",
    "ريقيف_موديلس_ريقيف_بيانات_نوع_ريق_IF_بيانات_نوع_ديفينيتيون_تاريخ_يدينتيفير": "reqif.models.reqif_data_type.ReqIFDataTypeDefinitionDateIdentifier",
    "ريقيف_موديلس_ريقيف_بيانات_نوع_ريق_IF_بيانات_نوع_ديفينيتيون_ريل": "reqif.models.reqif_data_type.ReqIFDataTypeDefinitionReal",
    "ريقيف_موديلس_ريقيف_بيانات_نوع_ريق_IF_بيانات_نوع_ديفينيتيون_نص": "reqif.models.reqif_data_type.ReqIFDataTypeDefinitionString",
    "ريقيف_موديلس_ريقيف_بيانات_نوع_ريق_IF_بيانات_نوع_ديفينيتيون_نص_إنشاء": "reqif.models.reqif_data_type.ReqIFDataTypeDefinitionString.create",
    "ريقيف_موديلس_ريقيف_بيانات_نوع_ريق_IF_بيانات_نوع_ديفينيتيون_ينتيجير": "reqif.models.reqif_data_type.ReqIFDataTypeDefinitionInteger",
    "ريقيف_موديلس_ريقيف_بيانات_نوع_ريق_IF_بيانات_نوع_ديفينيتيون_ينوميراتيون": "reqif.models.reqif_data_type.ReqIFDataTypeDefinitionEnumeration",
    "ريقيف_موديلس_ريقيف_بيانات_نوع_ريق_IF_بيانات_نوع_ديفينيتيون_ينوميراتيون_إنشاء": "reqif.models.reqif_data_type.ReqIFDataTypeDefinitionEnumeration.create",
    "ريقيف_موديلس_ريقيف_بيانات_نوع_ريق_IF_ينوم_قيمة": "reqif.models.reqif_data_type.ReqIFEnumValue",
    "ريقيف_موديلس_ريقيف_بيانات_نوع_ريق_IF_ينوم_قيمة_إنشاء": "reqif.models.reqif_data_type.ReqIFEnumValue.create",
    "ريقيف_موديلس_ريقيف_ريق_يف_كونتينت_ريق_IF_ريق_IF_كونتينت": "reqif.models.reqif_req_if_content.ReqIFReqIFContent",
    "ريقيف_موديلس_ريقيف_ريقيف_هيدير_ريق_IF_ريق_IF_هيدير": "reqif.models.reqif_reqif_header.ReqIFReqIFHeader",
    "ريقيف_موديلس_ريقيف_ريقيف_هيدير_يمبتي_تاج": "reqif.models.reqif_reqif_header.EmptyTag",
    "ريقيف_موديلس_ريقيف_ريلاتيون_جمّع_ريق_IF_ريلاتيون_جمّع": "reqif.models.reqif_relation_group.ReqIFRelationGroup",
    "ريقيف_موديلس_ريقيف_ريلاتيون_جمّع_نوع_ريق_IF_ريلاتيون_جمّع_نوع": "reqif.models.reqif_relation_group_type.ReqIFRelationGroupType",
    "ريقيف_موديلس_ريقيف_سبيسيفيكاتيون_ريق_IF_سبيسيفيكاتيون": "reqif.models.reqif_specification.ReqIFSpecification",
    "ريقيف_موديلس_ريقيف_سبيسيفيكاتيون_نوع_ريق_IF_سبيسيفيكاتيون_نوع": "reqif.models.reqif_specification_type.ReqIFSpecificationType",
    "ريقيف_موديلس_ريقيف_سبيك_ريلاتيون_ريق_IF_سبيك_ريلاتيون": "reqif.models.reqif_spec_relation.ReqIFSpecRelation",
    "ريقيف_موديلس_ريقيف_سبيك_ريلاتيون_نوع_ريق_IF_سبيك_ريلاتيون_نوع": "reqif.models.reqif_spec_relation_type.ReqIFSpecRelationType",
    "ريقيف_موديلس_ريقيف_سبيك_هيرارتشي_ريق_IF_سبيك_هيرارتشي": "reqif.models.reqif_spec_hierarchy.ReqIFSpecHierarchy",
    "ريقيف_موديلس_ريقيف_سبيك_هيرارتشي_ريق_IF_سبيك_هيرارتشي_أضف_تشيلد": "reqif.models.reqif_spec_hierarchy.ReqIFSpecHierarchy.add_child",
    "ريقيف_موديلس_ريقيف_سبيك_هيرارتشي_ريق_IF_سبيك_هيرارتشي_كالكولات_أساس_ليفيل": "reqif.models.reqif_spec_hierarchy.ReqIFSpecHierarchy.calculate_base_level",
    "ريقيف_موديلس_ريقيف_سبيك_هيرارتشي_يديتابل_اتريبوت_ريف": "reqif.models.reqif_spec_hierarchy.EditableAttributeRef",
    "ريقيف_موديلس_ريقيف_سبيك_وبجيكت_ريق_IF_سبيك_وبجيكت": "reqif.models.reqif_spec_object.ReqIFSpecObject",
    "ريقيف_موديلس_ريقيف_سبيك_وبجيكت_ريق_IF_سبيك_وبجيكت_إنشاء": "reqif.models.reqif_spec_object.ReqIFSpecObject.create",
    "ريقيف_موديلس_ريقيف_سبيك_وبجيكت_سبيك_وبجيكت_اتريبوت": "reqif.models.reqif_spec_object.SpecObjectAttribute",
    "ريقيف_موديلس_ريقيف_سبيك_وبجيكت_نوع_افتراضي_قيمة_يمبتي_سيلف_كلوسيد_تاج": "reqif.models.reqif_spec_object_type.DefaultValueEmptySelfClosedTag",
    "ريقيف_موديلس_ريقيف_سبيك_وبجيكت_نوع_ريق_IF_سبيك_وبجيكت_نوع": "reqif.models.reqif_spec_object_type.ReqIFSpecObjectType",
    "ريقيف_موديلس_ريقيف_سبيك_وبجيكت_نوع_ريق_IF_سبيك_وبجيكت_نوع_إنشاء": "reqif.models.reqif_spec_object_type.ReqIFSpecObjectType.create",
    "ريقيف_موديلس_ريقيف_سبيك_وبجيكت_نوع_سبيك_اتريبوت_ديفينيتيون": "reqif.models.reqif_spec_object_type.SpecAttributeDefinition",
    "ريقيف_موديلس_ريقيف_سبيك_وبجيكت_نوع_سبيك_اتريبوت_ديفينيتيون_إنشاء": "reqif.models.reqif_spec_object_type.SpecAttributeDefinition.create",
    "ريقيف_موديلس_ريقيف_كور_كونتينت_ريق_IF_كور_كونتينت": "reqif.models.reqif_core_content.ReqIFCoreContent",
    "ريقيف_موديلس_ريقيف_ناميسباك_معلومات_ريق_IF_ناميسباك_معلومات": "reqif.models.reqif_namespace_info.ReqIFNamespaceInfo",
    "ريقيف_موديلس_ريقيف_ناميسباك_معلومات_ريق_IF_ناميسباك_معلومات_إنشاء_افتراضي": "reqif.models.reqif_namespace_info.ReqIFNamespaceInfo.create_default",
    "ريقيف_موديلس_ريقيف_ناميسباك_معلومات_ريق_IF_ناميسباك_معلومات_يمبتي": "reqif.models.reqif_namespace_info.ReqIFNamespaceInfo.empty",
    "ريقيف_هيلبيرس_ديبوج_اوتو_ديسكريبيد": "reqif.helpers.debug.auto_described",
    "ريقيف_هيلبيرس_ديبوج_اوتو_نص": "reqif.helpers.debug.auto_str",
    "ريقيف_هيلبيرس_ريقيف_تاريخ_ووقت_إنشاء_ريقيف_تاريخ_ووقت_نو": "reqif.helpers.reqif_datetime.create_reqif_datetime_now",
    "ريقيف_هيلبيرس_ريقيف_تاريخ_ووقت_ريقيف_تاريخ_ووقت_فورمات": "reqif.helpers.reqif_datetime.reqif_datetime_format",
    "ريقيف_هيلبيرس_لكسمل_لكسمل_ستريب_ناميسباك_فروم_كسمل": "reqif.helpers.lxml.lxml_strip_namespace_from_xml",
    "ريقيف_هيلبيرس_لكسمل_لكسمل_سترينجيفي_تشيلدرين": "reqif.helpers.lxml.lxml_stringify_children",
    "ريقيف_هيلبيرس_لكسمل_لكسمل_سترينجيفي_ناميسباسيد_تشيلدرين": "reqif.helpers.lxml.lxml_stringify_namespaced_children",
    "ريقيف_هيلبيرس_لكسمل_لكسمل_سترينجيفي_نود": "reqif.helpers.lxml.lxml_stringify_node",
    "ريقيف_هيلبيرس_لكسمل_لكسمل_فرّغ_نود": "reqif.helpers.lxml.lxml_dump_node",
    "ريقيف_هيلبيرس_لكسمل_لكسمل_كونفيرت_إلى_ريقيف_نس_كسهتمل_نص": "reqif.helpers.lxml.lxml_convert_to_reqif_ns_xhtml_string",
    "ريقيف_هيلبيرس_لكسمل_لكسمل_كونفيرت_تشيلدرين_فروم_ريقيف_نس_كسهتمل_نص": "reqif.helpers.lxml.lxml_convert_children_from_reqif_ns_xhtml_string",
    "ريقيف_هيلبيرس_لكسمل_لكسمل_كونفيرت_فروم_ريقيف_نس_كسهتمل_نص": "reqif.helpers.lxml.lxml_convert_from_reqif_ns_xhtml_string",
    "ريقيف_هيلبيرس_لكسمل_لكسمل_هل_سيلف_كلوسيد_تاج": "reqif.helpers.lxml.lxml_is_self_closed_tag",
    "ريقيف_هيلبيرس_لكسمل_لكسمل_هل_كومينت_نود": "reqif.helpers.lxml.lxml_is_comment_node",
    "ريقيف_هيلبيرس_لكسمل_لكسمل_يسكاب_تيتل": "reqif.helpers.lxml.lxml_escape_title",
    "ريقيف_هيلبيرس_لكسمل_لكسمل_يسكاب_فور_هتمل": "reqif.helpers.lxml.lxml_escape_for_html",
    "ريقيف_هيلبيرس_نص_كسهتمل_يندينت_ريقيف_ونيندينت_كسهتمل_نص": "reqif.helpers.string.xhtml_indent.reqif_unindent_xhtml_string",
    "ريقيف_هيلبيرس_نص_كسهتمل_يندينت_ريقيف_يندينت_كسهتمل_نص": "reqif.helpers.string.xhtml_indent.reqif_indent_xhtml_string",
    "ريقيف_هيلبيرس_نص_يسكاب_ريقيف_يسكاب": "reqif.helpers.string.escape.reqif_escape",
    "ريقيف_هيلبيرس_نص_يسكاب_ريقيف_يسكاب_تيتل": "reqif.helpers.string.escape.reqif_escape_title",
    "ريقيف_وبجيكت_لوكوب_ريق_IF_وبجيكت_لوكوب": "reqif.object_lookup.ReqIFObjectLookup",
    "ريقيف_وبجيكت_لوكوب_ريق_IF_وبجيكت_لوكوب_جلب_بيانات_نوع_حسب_ريف": "reqif.object_lookup.ReqIFObjectLookup.get_data_type_by_ref",
    "ريقيف_وبجيكت_لوكوب_ريق_IF_وبجيكت_لوكوب_جلب_سبيك_نوع_حسب_ريف": "reqif.object_lookup.ReqIFObjectLookup.get_spec_type_by_ref",
    "ريقيف_وبجيكت_لوكوب_ريق_IF_وبجيكت_لوكوب_جلب_سبيك_وبجيكت_بارينتس": "reqif.object_lookup.ReqIFObjectLookup.get_spec_object_parents",
    "ريقيف_وبجيكت_لوكوب_ريق_IF_وبجيكت_لوكوب_جلب_سبيك_وبجيكت_حسب_ريف": "reqif.object_lookup.ReqIFObjectLookup.get_spec_object_by_ref",
    "ريقيف_وبجيكت_لوكوب_ريق_IF_وبجيكت_لوكوب_سبيك_وبجيكت_يكسيستس": "reqif.object_lookup.ReqIFObjectLookup.spec_object_exists",
    "ريقيف_وبجيكت_لوكوب_ريق_IF_وبجيكت_لوكوب_يمبتي": "reqif.object_lookup.ReqIFObjectLookup.empty",
    "ريقيف_ونبارسير_ريق_IFZ_ونبارسير": "reqif.unparser.ReqIFZUnparser",
    "ريقيف_ونبارسير_ريق_IFZ_ونبارسير_ونبارس": "reqif.unparser.ReqIFZUnparser.unparse",
    "ريقيف_ونبارسير_ريق_IF_ونبارسير": "reqif.unparser.ReqIFUnparser",
    "ريقيف_ونبارسير_ريق_IF_ونبارسير_ونبارس": "reqif.unparser.ReqIFUnparser.unparse",
    "ريقيف_ونبارسير_ريق_IF_ونبارسير_ونبارس_ناميسباك_معلومات": "reqif.unparser.ReqIFUnparser.unparse_namespace_info",
}

REQIF_CONSTS = {
    "ريقيف_PATH_TO_REQIF_ROOT": "reqif.PATH_TO_REQIF_ROOT",
    "ريقيف_بارسيرس_اتريبوت_قيمة_بارسير_اتريبوت_DATE_تيمبلات": "reqif.parsers.attribute_value_parser.ATTRIBUTE_DATE_TEMPLATE",
    "ريقيف_بارسيرس_اتريبوت_قيمة_بارسير_اتريبوت_ENUM_VALUE_تيمبلات": "reqif.parsers.attribute_value_parser.ATTRIBUTE_ENUM_VALUE_TEMPLATE",
    "ريقيف_بارسيرس_اتريبوت_قيمة_بارسير_اتريبوت_REAL_تيمبلات": "reqif.parsers.attribute_value_parser.ATTRIBUTE_REAL_TEMPLATE",
    "ريقيف_بارسيرس_اتريبوت_قيمة_بارسير_اتريبوت_XHTML_تيمبلات": "reqif.parsers.attribute_value_parser.ATTRIBUTE_XHTML_TEMPLATE",
    "ريقيف_بارسيرس_اتريبوت_قيمة_بارسير_اتريبوت_بولين_تيمبلات": "reqif.parsers.attribute_value_parser.ATTRIBUTE_BOOLEAN_TEMPLATE",
    "ريقيف_بارسيرس_اتريبوت_قيمة_بارسير_اتريبوت_نص_تيمبلات": "reqif.parsers.attribute_value_parser.ATTRIBUTE_STRING_TEMPLATE",
    "ريقيف_بارسيرس_اتريبوت_قيمة_بارسير_اتريبوت_ينتيجير_تيمبلات": "reqif.parsers.attribute_value_parser.ATTRIBUTE_INTEGER_TEMPLATE",
    "ريقيف_بارسيرس_اتريبوت_قيمة_بارسير_اتريبوت_ينوميراتيون_تيمبلات": "reqif.parsers.attribute_value_parser.ATTRIBUTE_ENUMERATION_TEMPLATE",
    "ريقيف_بارسيرس_اتريبوت_قيمة_بارسير_اتريبوت_ينوميراتيون_تيمبلات_اعكس": "reqif.parsers.attribute_value_parser.ATTRIBUTE_ENUMERATION_TEMPLATE_REVERSE",
    "ريقيف_كلي_مين_ROOT_PATH": "reqif.cli.main.ROOT_PATH",
    "ريقيف_كوماندس_انونيميز_انونيميز_انونيميزيد": "reqif.commands.anonymize.anonymize.ANONYMIZED",
    "ريقيف_كوماندس_فاليدات_فاليدات_PATH_TO_REQIF_ROOT": "reqif.commands.validate.validate.PATH_TO_REQIF_ROOT",
    "ريقيف_موديلس_ريقيف_ناميسباك_معلومات_ريق_IF_ناميسباك_معلومات_REQIF_XSD": "reqif.models.reqif_namespace_info.ReqIFNamespaceInfo.REQIF_XSD",
    "ريقيف_هيلبيرس_نص_كسهتمل_يندينت_بادينج_14": "reqif.helpers.string.xhtml_indent.PADDING_14",
    "ريقيف_هيلبيرس_نص_كسهتمل_يندينت_بادينج_16": "reqif.helpers.string.xhtml_indent.PADDING_16",
    "ريقيف_ونبارسير_ZIP_ديفلاتيد": "reqif.unparser.ZIP_DEFLATED",
}

IMPORT_MODULES = ['reqif', 'reqif.cli.cli_arg_parser', 'reqif.cli.main', 'reqif.commands.anonymize.anonymize', 'reqif.commands.dump.dump', 'reqif.commands.format.format', 'reqif.commands.passthrough.passthrough', 'reqif.commands.validate.validate', 'reqif.commands.version.version_command', 'reqif.helpers.debug', 'reqif.helpers.lxml', 'reqif.helpers.reqif_datetime', 'reqif.helpers.string.escape', 'reqif.helpers.string.xhtml_indent', 'reqif.models.error_handling', 'reqif.models.reqif_core_content', 'reqif.models.reqif_data_type', 'reqif.models.reqif_namespace_info', 'reqif.models.reqif_relation_group', 'reqif.models.reqif_relation_group_type', 'reqif.models.reqif_req_if_content', 'reqif.models.reqif_reqif_header', 'reqif.models.reqif_spec_hierarchy', 'reqif.models.reqif_spec_object', 'reqif.models.reqif_spec_object_type', 'reqif.models.reqif_spec_relation', 'reqif.models.reqif_spec_relation_type', 'reqif.models.reqif_specification', 'reqif.models.reqif_specification_type', 'reqif.models.reqif_types', 'reqif.object_lookup', 'reqif.parser', 'reqif.parsers.alternative_id_parser', 'reqif.parsers.attribute_definition_parser', 'reqif.parsers.attribute_value_parser', 'reqif.parsers.data_type_parser', 'reqif.parsers.header_parser', 'reqif.parsers.relation_group_parser', 'reqif.parsers.spec_hierarchy_parser', 'reqif.parsers.spec_object_parser', 'reqif.parsers.spec_relation_parser', 'reqif.parsers.specification_parser', 'reqif.progress', 'reqif.reqif_bundle', 'reqif.specification_iterator', 'reqif.unparser']
IMPORT_CHECK = r"(?<![\w.])(?:reqif)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REQIF_HELP = [
    "# reqif - مكتبة reqif للغة APL",
]

_REQIF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _reqif_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REQIF_CONSTS:
        return REQIF_CONSTS[word]
    if word in REQIF_FUNCS:
        return REQIF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REQIF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REQIF_TOKEN.sub(_reqif_replace, text)
