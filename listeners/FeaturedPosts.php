<?php

namespace App\Listeners;

// The one rule for every featured list (the /articles page, each category page and featured.json): posts with
// `featured: true` in their front matter, newest first, at most `featured_posts_count` of them. A newer featured
// post pushes the oldest one out, so the list never needs a hand edit of old posts to stay current.
class FeaturedPosts
{
    public static function pick($posts, $count)
    {
        return $posts
            ->filter(fn ($post) => (bool) $post->featured)
            ->sortByDesc(fn ($post) => $post->date)
            ->take((int) $count);
    }
}
