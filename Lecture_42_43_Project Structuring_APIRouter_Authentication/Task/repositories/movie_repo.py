from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models import Movie

class MovieRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all_movies(self):
        select_all = select(Movie)
        result = await self.db.scalars(select_all)

        return result.all()

    async def get_movie_by_id(self, movie_id: int):
        select_movie = select(Movie).where(Movie.id == movie_id)
        result = await self.db.scalars(select_movie)

        movie = result.first()

        return movie


    async def create_movie(self, title: str, director: str, release_year: int, duration_minutes: int, is_deleted: bool):
        movie = Movie(title = title, director = director, release_year = release_year, duration_minutes = duration_minutes, is_deleted = is_deleted)
        self.db.add(movie)
        await self.db.commit()

        return movie


    async def patch_movie(self, movie_id: int, data: dict):
        movie = await self.get_movie_by_id(movie_id)
        if movie is None:
            return None

        for field, value in data.items():
            setattr(movie, field, value)

        await self.db.commit()
        return movie


    async def delete_movie(self, movie_id: int):
        movie = await self.get_movie_by_id(movie_id)
        await self.db.delete(movie)
        await self.db.commit()

        #return movie
        return None