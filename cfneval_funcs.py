"""مولّد تلقائياً — مكتبة cfneval لـ APL.

مكتبة cfneval للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cfneval، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CFNEVAL_FUNCS = {
    "كفنيفال_بيهاف_ستيبس_ريجيستير_بيهاف_ستيبس": "cfneval.behave_steps.register_behave_steps",
    "كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور": "cfneval.template_evaluator.TemplateEvaluator",
    "كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_أضف_باراميتير": "cfneval.template_evaluator.TemplateEvaluator.add_parameter",
    "كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_أضف_باراميتيرس": "cfneval.template_evaluator.TemplateEvaluator.add_parameters",
    "كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_أضف_موك": "cfneval.template_evaluator.TemplateEvaluator.add_mock",
    "كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_أضف_يكسبورت": "cfneval.template_evaluator.TemplateEvaluator.add_export",
    "كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_أضف_يكسبورتس": "cfneval.template_evaluator.TemplateEvaluator.add_exports",
    "كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_جلب_يفيكتيف_تيمبلات": "cfneval.template_evaluator.TemplateEvaluator.get_effective_template",
    "كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_جينيرات_يفيكتيف_تيمبلات": "cfneval.template_evaluator.TemplateEvaluator.generate_effective_template",
    "كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_ضبط_تيمبلات": "cfneval.template_evaluator.TemplateEvaluator.set_template",
    "كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_هل_شرط_صحيح": "cfneval.template_evaluator.TemplateEvaluator.is_condition_true",
    "كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_ويل_ريساورك_بي_كريتيد": "cfneval.template_evaluator.TemplateEvaluator.will_resource_be_created",
    "كفنيفال_ريساورك_اتريبوت_بوندل_اكم_ريجيستير_بوندليد_أنواع": "cfneval.resource_attribute_bundle.acm.register_bundled_types",
    "كفنيفال_ريساورك_اتريبوت_بوندل_اكم_سيرت_اتريبوت_جينيراتور": "cfneval.resource_attribute_bundle.acm.CertAttributeGenerator",
    "كفنيفال_ريساورك_اتريبوت_بوندل_اكم_سيرت_اتريبوت_جينيراتور_جلب_ريف": "cfneval.resource_attribute_bundle.acm.CertAttributeGenerator.get_ref",
    "كفنيفال_ريساورك_اتريبوت_بوندل_ريجيستير_بوندليد_أنواع": "cfneval.resource_attribute_bundle.register_bundled_types",
    "كفنيفال_ريساورك_اتريبوت_بوندل_سم_بارام_ستور_اتريبوت_جينيراتور": "cfneval.resource_attribute_bundle.ssm.ParamStoreAttributeGenerator",
    "كفنيفال_ريساورك_اتريبوت_بوندل_سم_بارام_ستور_اتريبوت_جينيراتور_جلب_اتريبوتيس": "cfneval.resource_attribute_bundle.ssm.ParamStoreAttributeGenerator.get_attributes",
    "كفنيفال_ريساورك_اتريبوت_بوندل_سم_بارام_ستور_اتريبوت_جينيراتور_جلب_ريف": "cfneval.resource_attribute_bundle.ssm.ParamStoreAttributeGenerator.get_ref",
    "كفنيفال_ريساورك_اتريبوت_بوندل_سم_ريجيستير_بوندليد_أنواع": "cfneval.resource_attribute_bundle.ssm.register_bundled_types",
    "كفنيفال_ريساورك_اتريبوت_بوندل_يكس_ريجيستير_بوندليد_أنواع": "cfneval.resource_attribute_bundle.ecs.register_bundled_types",
    "كفنيفال_ريساورك_اتريبوت_بوندل_يكس_يكس_سيرفيك_اتريبوت_جينيراتور": "cfneval.resource_attribute_bundle.ecs.EcsServiceAttributeGenerator",
    "كفنيفال_ريساورك_اتريبوت_بوندل_يكس_يكس_سيرفيك_اتريبوت_جينيراتور_جلب_اتريبوتيس": "cfneval.resource_attribute_bundle.ecs.EcsServiceAttributeGenerator.get_attributes",
    "كفنيفال_ريساورك_اتريبوت_بوندل_يكس_يكس_سيرفيك_اتريبوت_جينيراتور_جلب_ريف": "cfneval.resource_attribute_bundle.ecs.EcsServiceAttributeGenerator.get_ref",
    "كفنيفال_ريساورك_اتريبوت_بوندل_يكس_يكس_كلوستير_اتريبوت_جينيراتور": "cfneval.resource_attribute_bundle.ecs.EcsClusterAttributeGenerator",
    "كفنيفال_ريساورك_اتريبوت_بوندل_يكس_يكس_كلوستير_اتريبوت_جينيراتور_جلب_اتريبوتيس": "cfneval.resource_attribute_bundle.ecs.EcsClusterAttributeGenerator.get_attributes",
    "كفنيفال_ريساورك_اتريبوت_بوندل_يكس_يكس_كلوستير_اتريبوت_جينيراتور_جلب_ريف": "cfneval.resource_attribute_bundle.ecs.EcsClusterAttributeGenerator.get_ref",
    "كفنيفال_ريساورك_اتريبوت_بوندل_يلبف_2_ريجيستير_بوندليد_أنواع": "cfneval.resource_attribute_bundle.elbv2.register_bundled_types",
    "كفنيفال_ريساورك_اتريبوت_بوندل_يلبف_2_يلب_تارجيت_جمّع_اتريبوت_جينيراتور": "cfneval.resource_attribute_bundle.elbv2.ElbTargetGroupAttributeGenerator",
    "كفنيفال_ريساورك_اتريبوت_بوندل_يلبف_2_يلب_تارجيت_جمّع_اتريبوت_جينيراتور_جلب_اتريبوتيس": "cfneval.resource_attribute_bundle.elbv2.ElbTargetGroupAttributeGenerator.get_attributes",
    "كفنيفال_ريساورك_اتريبوت_بوندل_يلبف_2_يلب_تارجيت_جمّع_اتريبوت_جينيراتور_جلب_ريف": "cfneval.resource_attribute_bundle.elbv2.ElbTargetGroupAttributeGenerator.get_ref",
    "كفنيفال_ريساورك_اتريبوت_جينيراتور_ريساورك_اتريبوت_جينيراتور": "cfneval.resource_attribute_generator.ResourceAttributeGenerator",
    "كفنيفال_ريساورك_اتريبوت_جينيراتور_ريساورك_اتريبوت_جينيراتور_جلب_اتريبوتيس": "cfneval.resource_attribute_generator.ResourceAttributeGenerator.get_attributes",
    "كفنيفال_ريساورك_اتريبوت_جينيراتور_ريساورك_اتريبوت_جينيراتور_جلب_ريف": "cfneval.resource_attribute_generator.ResourceAttributeGenerator.get_ref",
    "كفنيفال_ريساورك_اتريبوت_جينيراتور_ريساورك_اتريبوت_جينيراتور_جينيرات_عشوائي_ريساورك_اسم": "cfneval.resource_attribute_generator.ResourceAttributeGenerator.generate_random_resource_name",
    "كفنيفال_ريساورك_اتريبوتيس_ريساورك_اتريبوت_ريجيستري": "cfneval.resource_attributes.ResourceAttributeRegistry",
    "كفنيفال_ريساورك_اتريبوتيس_ريساورك_اتريبوت_ريجيستري_ريجيستير_ريساورك_اتريبوتيس": "cfneval.resource_attributes.ResourceAttributeRegistry.register_resource_attributes",
    "كفنيفال_ريساورك_اتريبوتيس_ريساورك_اتريبوت_ريجيستري_يفالوات_اتريبوتيس": "cfneval.resource_attributes.ResourceAttributeRegistry.evaluate_attributes",
    "كفنيفال_ريساورك_اتريبوتيس_ريساورك_اتريبوت_ريجيستري_يفالوات_ريف": "cfneval.resource_attributes.ResourceAttributeRegistry.evaluate_ref",
    "كفنيفال_ستيبس_بيهاف_ثين_ستيب_يمبل": "cfneval.steps.behave_then.step_impl",
    "كفنيفال_ستيبس_بيهاف_جيفين_ستيب_يمبل": "cfneval.steps.behave_given.step_impl",
    "كفنيفال_ستيبس_بيهاف_وهين_ستيب_يمبل": "cfneval.steps.behave_when.step_impl",
}

CFNEVAL_CONSTS = {
}

IMPORT_MODULES = ['cfneval', 'cfneval.behave_steps', 'cfneval.resource_attribute_bundle', 'cfneval.resource_attribute_bundle.acm', 'cfneval.resource_attribute_bundle.ecs', 'cfneval.resource_attribute_bundle.elbv2', 'cfneval.resource_attribute_bundle.ssm', 'cfneval.resource_attribute_generator', 'cfneval.resource_attributes', 'cfneval.steps.behave_given', 'cfneval.steps.behave_then', 'cfneval.steps.behave_when', 'cfneval.template_evaluator']
IMPORT_CHECK = r"(?<![\w.])(?:cfneval)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CFNEVAL_HELP = [
    "# cfneval - مكتبة cfneval للغة APL",
]

_CFNEVAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cfneval_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CFNEVAL_CONSTS:
        return CFNEVAL_CONSTS[word]
    if word in CFNEVAL_FUNCS:
        return CFNEVAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CFNEVAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CFNEVAL_TOKEN.sub(_cfneval_replace, text)
