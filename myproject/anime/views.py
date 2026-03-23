from django.contrib.syndication.views import Feed

from myproject.anime.models import AnimePage

class LatestAnimeFeed(Feed):
    title = "Anime Blog site news"
    link = "/latest/feed/"
    description = "Updates on anime articles."

    def items(self):
        return AnimePage.objects.order_by("-first_published_at")[:5]

    def item_title(self, item):
        return item.title

    def item_description(self, item):
        return f"""
        Rating: {item.rating} <br>
        Popularity: {item.popularity} <br>
        Episodes: {item.episode_count} <br>
        Plot: {item.plot}
        """

    def item_link(self, item):
        return item.url

    def item_pubdate(self, item):
        return item.first_published_at