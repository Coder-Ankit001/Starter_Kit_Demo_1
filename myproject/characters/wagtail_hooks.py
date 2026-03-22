from wagtail.snippets.views.snippets import SnippetViewSet
from .models import Character
from wagtail.snippets.models import register_snippet


class CharacterViewSet(SnippetViewSet):
    model = Character
    form_fields = ["name", "votes", "gender", "skills"]
    list_display = ["name", "votes", "gender"]
    list_filter = ["gender"]
    search_fields = ["name", "gender"]
    icon = "user"
    choose_one_text = "Choose a Character"
    choose_another_text = "Choose another Character"
    edit_item_text = "Edit this Character"


register_snippet(CharacterViewSet)
