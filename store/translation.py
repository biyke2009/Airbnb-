from .models import Property
from modeltranslation.translator import TranslationOptions,register

@register(Property)
class PropertyTranslation(TranslationOptions):
    fields= ('title','description',)



