from app.repositories.base_repository import BaseRepository


class AnalyticsRepository(BaseRepository):

    def __init__(self):
        super().__init__("analytics")