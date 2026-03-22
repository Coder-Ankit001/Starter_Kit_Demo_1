from wagtail import hooks
from wagtail.admin.viewsets.pages import PageListingViewSet
from wagtail.admin.ui.tables import Column
from myproject.anime.models import AnimePage


class AnimePageFilterSet(PageListingViewSet.filterset_class):
    class Meta:
        model = AnimePage
        fields = ["status"]


class AnimePageListingViewSet(PageListingViewSet):
    icon = "globe"
    menu_label = "All Anime"
    add_to_admin_menu = True
    model = AnimePage
    filterset_class = AnimePageFilterSet

    columns = PageListingViewSet.columns + [
        Column("rating", label="Rating", sort_key="rating"),
        Column("status", label="Status", sort_key="status"),
    ]


anime_page_listing_viewset = AnimePageListingViewSet("anime_pages")


@hooks.register("register_admin_viewset")
def register_blog_page_listing_viewset():
    return anime_page_listing_viewset
