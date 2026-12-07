"""reel-thumbs: pick the best thumbnail frames from a video."""

from .thumbs import pick_thumbnails, score_frame

__version__ = "0.1.0"
__all__ = ["score_frame", "pick_thumbnails", "__version__"]
