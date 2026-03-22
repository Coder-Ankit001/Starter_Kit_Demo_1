from django.db import models

# Create your models here.
from django.conf import settings
from django.db import models
from django.core.paginator import PageNotAnInteger, Paginator, EmptyPage

from wagtail.admin.panels import FieldPanel, HelpPanel
from wagtail.fields import RichTextField
from wagtail.search import index

from wagtail.fields import StreamField
from myproject.utils.models import BasePage
from myproject.utils.blocks import CaptionedImageBlock


from modelcluster.models import ParentalManyToManyField

from myproject.genres.models import Genre
from myproject.studios.models import Studio
from myproject.characters.models import Character

from myproject.utils.blocks import AccordionBlock


class MyPage(BasePage):
    template = "anime/my_page.html"
    parent_page_types = ["home.HomePage"]
    content = StreamField(
        [("accordion", AccordionBlock())],
        blank=True,
        null=True,
    )

    content_panels = BasePage.content_panels + [
        FieldPanel("content"),
    ]


class AnimePage(BasePage):
    template = "anime/anime_page.html"
    parent_page_types = ["anime.AnimeListingPage"]

    featured_image = StreamField(
        [("poster", CaptionedImageBlock())],
        blank=True,
        null=True,
        max_num=1,
    )

    STATUS_CHOICE = [
        ("ongoing", "Ongoing"),
        ("finished", "Finished"),
        ("upcomming", "Upcomming"),
    ]
    rating = models.DecimalField(max_digits=4, decimal_places=2)
    popularity = models.IntegerField()
    episode_count = models.IntegerField(default=0)
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICE, blank=True, null=True
    )
    demographics = models.CharField(max_length=100)
    date_published = models.DateField(
        blank=True, null=True, verbose_name="Date article published"
    )
    plot = RichTextField(blank=True)

    character = models.ForeignKey(
        Character,
        on_delete=models.SET_NULL,
        related_name="animes",
        null=True,
        blank=True,
    )
    genres = ParentalManyToManyField(
        Genre,
        related_name="animes",
        blank=True,
    )
    studio = models.ForeignKey(
        Studio,
        on_delete=models.SET_NULL,
        related_name="animes",
        blank=True,
        null=True,
    )

    search_fields = BasePage.search_fields + [
        index.SearchField("plot"),
        index.FilterField("demographics"),
    ]

    content_panels = BasePage.content_panels + [
        FieldPanel("featured_image"),
        FieldPanel("rating"),
        FieldPanel("popularity"),
        FieldPanel("episode_count"),
        FieldPanel("demographics"),
        FieldPanel("date_published"),
        FieldPanel("status"),
        FieldPanel("character"),
        FieldPanel("genres"),
        FieldPanel("studio"),
        FieldPanel("plot"),
    ]

    def __str__(self):
        return self.title


class AnimeListingPage(BasePage):
    template = "anime/anime_listing_page.html"
    subpage_types = ["anime.AnimePage"]
    max_count = 1
    banner = StreamField(
        [("image", CaptionedImageBlock())],
        blank=True,
        null=True,
        max_num=1,
    )

    introduction = RichTextField(blank=True)

    search_fields = BasePage.search_fields + [index.SearchField("introduction")]

    content_panels = BasePage.content_panels + [
        FieldPanel("introduction"),
        FieldPanel("banner"),
        HelpPanel("This page will automatically display child Anime pages."),
    ]

    def paginate_queryset(self, queryset, request):
        """Paginate the queryset."""
        page_number = request.GET.get("page", 1)
        paginator = Paginator(queryset, settings.DEFAULT_PER_PAGE)
        try:
            page = paginator.page(page_number)
        except PageNotAnInteger:
            page = paginator.page(1)
        except EmptyPage:
            page = paginator.page(paginator.num_pages)
        return (paginator, page, page.object_list, page.has_other_pages())

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)
        queryset = (
            AnimePage.objects.child_of(self)
            .live()
            .public()
            .order_by("-first_published_at")
        )

        genre_slug = request.GET.get("genre", "").strip()
        matched_genre = None
        if genre_slug:
            try:
                matched_genre = Genre.objects.get(slug=genre_slug)
                queryset = queryset.filter(genres__slug=genre_slug)
                context["query"] = genre_slug
            except Genre.DoesNotExist:
                pass

        search_query = request.GET.get("anime_q", "").strip()
        if search_query:
            queryset = queryset.filter(title__icontains=search_query)
            context["query"] = search_query

        # Paginate anime pages
        paginator, page, _object_list, is_paginated = self.paginate_queryset(
            queryset, request
        )
        context["paginator"] = paginator
        context["paginator_page"] = page
        context["is_paginated"] = is_paginated
        context["genres"] = Genre.objects.all().order_by("title")
        context["curr_genre"] = matched_genre

        return context
    