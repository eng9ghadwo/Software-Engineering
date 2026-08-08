from django import template

register = template.Library()

# 1. تكبير الحروف
@register.filter
def to_upper(value):
    return str(value).upper()

# 2. تصغير الحروف
@register.filter
def to_lower(value):
    return str(value).lower()

# 3. جعل الحرف الأول كبيراً
@register.filter
def capitalize_first(value):
    return str(value).capitalize()

# 4. عكس حالة الحروف (كبير إلى صغي والعكس)
@register.filter
def swap_case(value):
    return str(value).swapcase()

# 5. عكس النص كاملاً
@register.filter
def reverse_str(value):
    return str(value)[::-1]

# 6. إضافة تعجب في نهاية النص
@register.filter
def add_exclamation(value):
    return str(value) + "!"

# 7. تكرار النص مرتين
@register.filter
def repeat_twice(value):
    return str(value) * 2

# 8. إزالة المسافات من النص
@register.filter
def remove_spaces(value):
    return str(value).replace(" ", "")

# 9. تقصير النص إلى عدد محدد
@register.filter
def truncate_custom(value, length=10):
    return str(value)[:int(length)]

# 10. فلتر المهندسة ريم الخاص بكن
@register.filter
def engineer_reem_filter(value):
    return f"✨ [   تمت المعالجة بواسطة غدو]: {value}"