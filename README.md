# مكتبة cfneval للغة APL

مكتبة cfneval للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cfneval`.

## التثبيت

```
عمار مكتبة تحميل cfneval
```

أو من داخل مشروعك:

```apl
استورد cfneval
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cfneval`، فلازم تكون متسطبة:

```
pip install cfneval
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 42، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كفنيفال_بيهاف_ستيبس_ريجيستير_بيهاف_ستيبس` | `cfneval.behave_steps.register_behave_steps` | دالة |
| `كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور` | `cfneval.template_evaluator.TemplateEvaluator` | دالة |
| `كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_أضف_باراميتير` | `cfneval.template_evaluator.TemplateEvaluator.add_parameter` | دالة |
| `كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_أضف_باراميتيرس` | `cfneval.template_evaluator.TemplateEvaluator.add_parameters` | دالة |
| `كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_أضف_موك` | `cfneval.template_evaluator.TemplateEvaluator.add_mock` | دالة |
| `كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_أضف_يكسبورت` | `cfneval.template_evaluator.TemplateEvaluator.add_export` | دالة |
| `كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_أضف_يكسبورتس` | `cfneval.template_evaluator.TemplateEvaluator.add_exports` | دالة |
| `كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_جلب_يفيكتيف_تيمبلات` | `cfneval.template_evaluator.TemplateEvaluator.get_effective_template` | دالة |
| `كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_جينيرات_يفيكتيف_تيمبلات` | `cfneval.template_evaluator.TemplateEvaluator.generate_effective_template` | دالة |
| `كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_ضبط_تيمبلات` | `cfneval.template_evaluator.TemplateEvaluator.set_template` | دالة |
| `كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_هل_شرط_صحيح` | `cfneval.template_evaluator.TemplateEvaluator.is_condition_true` | دالة |
| `كفنيفال_تيمبلات_يفالواتور_تيمبلات_يفالواتور_ويل_ريساورك_بي_كريتيد` | `cfneval.template_evaluator.TemplateEvaluator.will_resource_be_created` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_اكم_ريجيستير_بوندليد_أنواع` | `cfneval.resource_attribute_bundle.acm.register_bundled_types` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_اكم_سيرت_اتريبوت_جينيراتور` | `cfneval.resource_attribute_bundle.acm.CertAttributeGenerator` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_اكم_سيرت_اتريبوت_جينيراتور_جلب_ريف` | `cfneval.resource_attribute_bundle.acm.CertAttributeGenerator.get_ref` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_ريجيستير_بوندليد_أنواع` | `cfneval.resource_attribute_bundle.register_bundled_types` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_سم_بارام_ستور_اتريبوت_جينيراتور` | `cfneval.resource_attribute_bundle.ssm.ParamStoreAttributeGenerator` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_سم_بارام_ستور_اتريبوت_جينيراتور_جلب_اتريبوتيس` | `cfneval.resource_attribute_bundle.ssm.ParamStoreAttributeGenerator.get_attributes` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_سم_بارام_ستور_اتريبوت_جينيراتور_جلب_ريف` | `cfneval.resource_attribute_bundle.ssm.ParamStoreAttributeGenerator.get_ref` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_سم_ريجيستير_بوندليد_أنواع` | `cfneval.resource_attribute_bundle.ssm.register_bundled_types` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_يكس_ريجيستير_بوندليد_أنواع` | `cfneval.resource_attribute_bundle.ecs.register_bundled_types` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_يكس_يكس_سيرفيك_اتريبوت_جينيراتور` | `cfneval.resource_attribute_bundle.ecs.EcsServiceAttributeGenerator` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_يكس_يكس_سيرفيك_اتريبوت_جينيراتور_جلب_اتريبوتيس` | `cfneval.resource_attribute_bundle.ecs.EcsServiceAttributeGenerator.get_attributes` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_يكس_يكس_سيرفيك_اتريبوت_جينيراتور_جلب_ريف` | `cfneval.resource_attribute_bundle.ecs.EcsServiceAttributeGenerator.get_ref` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_يكس_يكس_كلوستير_اتريبوت_جينيراتور` | `cfneval.resource_attribute_bundle.ecs.EcsClusterAttributeGenerator` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_يكس_يكس_كلوستير_اتريبوت_جينيراتور_جلب_اتريبوتيس` | `cfneval.resource_attribute_bundle.ecs.EcsClusterAttributeGenerator.get_attributes` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_يكس_يكس_كلوستير_اتريبوت_جينيراتور_جلب_ريف` | `cfneval.resource_attribute_bundle.ecs.EcsClusterAttributeGenerator.get_ref` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_يلبف_2_ريجيستير_بوندليد_أنواع` | `cfneval.resource_attribute_bundle.elbv2.register_bundled_types` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_يلبف_2_يلب_تارجيت_جمّع_اتريبوت_جينيراتور` | `cfneval.resource_attribute_bundle.elbv2.ElbTargetGroupAttributeGenerator` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_يلبف_2_يلب_تارجيت_جمّع_اتريبوت_جينيراتور_جلب_اتريبوتيس` | `cfneval.resource_attribute_bundle.elbv2.ElbTargetGroupAttributeGenerator.get_attributes` | دالة |
| `كفنيفال_ريساورك_اتريبوت_بوندل_يلبف_2_يلب_تارجيت_جمّع_اتريبوت_جينيراتور_جلب_ريف` | `cfneval.resource_attribute_bundle.elbv2.ElbTargetGroupAttributeGenerator.get_ref` | دالة |
| `كفنيفال_ريساورك_اتريبوت_جينيراتور_ريساورك_اتريبوت_جينيراتور` | `cfneval.resource_attribute_generator.ResourceAttributeGenerator` | دالة |
| `كفنيفال_ريساورك_اتريبوت_جينيراتور_ريساورك_اتريبوت_جينيراتور_جلب_اتريبوتيس` | `cfneval.resource_attribute_generator.ResourceAttributeGenerator.get_attributes` | دالة |
| `كفنيفال_ريساورك_اتريبوت_جينيراتور_ريساورك_اتريبوت_جينيراتور_جلب_ريف` | `cfneval.resource_attribute_generator.ResourceAttributeGenerator.get_ref` | دالة |
| `كفنيفال_ريساورك_اتريبوت_جينيراتور_ريساورك_اتريبوت_جينيراتور_جينيرات_عشوائي_ريساورك_اسم` | `cfneval.resource_attribute_generator.ResourceAttributeGenerator.generate_random_resource_name` | دالة |
| `كفنيفال_ريساورك_اتريبوتيس_ريساورك_اتريبوت_ريجيستري` | `cfneval.resource_attributes.ResourceAttributeRegistry` | دالة |
| `كفنيفال_ريساورك_اتريبوتيس_ريساورك_اتريبوت_ريجيستري_ريجيستير_ريساورك_اتريبوتيس` | `cfneval.resource_attributes.ResourceAttributeRegistry.register_resource_attributes` | دالة |
| `كفنيفال_ريساورك_اتريبوتيس_ريساورك_اتريبوت_ريجيستري_يفالوات_اتريبوتيس` | `cfneval.resource_attributes.ResourceAttributeRegistry.evaluate_attributes` | دالة |
| `كفنيفال_ريساورك_اتريبوتيس_ريساورك_اتريبوت_ريجيستري_يفالوات_ريف` | `cfneval.resource_attributes.ResourceAttributeRegistry.evaluate_ref` | دالة |
| `كفنيفال_ستيبس_بيهاف_ثين_ستيب_يمبل` | `cfneval.steps.behave_then.step_impl` | دالة |
| `كفنيفال_ستيبس_بيهاف_جيفين_ستيب_يمبل` | `cfneval.steps.behave_given.step_impl` | دالة |
| `كفنيفال_ستيبس_بيهاف_وهين_ستيب_يمبل` | `cfneval.steps.behave_when.step_impl` | دالة |
