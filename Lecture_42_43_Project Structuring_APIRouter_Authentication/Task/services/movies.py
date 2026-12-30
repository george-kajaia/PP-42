from sqlalchemy.ext.asyncio import AsyncSession
from repositories import MovieRepository
from fastapi import HTTPException, status

class MovieService:
    def __init__(self, db: AsyncSession):
        self.repository = MovieRepository(db)


    async def get_all_movies(self):
        movies = await self.repository.get_all_movies()

        if not movies:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = 'Movie not found')

        return movies


    async def get_movie_by_id(self, movie_id):
        movie = await self.repository.get_movie_by_id(movie_id)

        if not movie:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = 'Movie not found')

        return movie


    async def create_movie(self, title: str, director: str, release_year: int, duration_minutes: int, is_deleted: bool):
        return await self.repository.create_movie(title, director, release_year, duration_minutes, is_deleted)

        
    async def patch_movie(self, movie_id: int, data: dict):
        movie = await self.repository.patch_movie(movie_id, data)

        if not movie:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = 'Movie not found')

        return movie


    async def delete_movie(self, movie_id):
        movie = await self.repository.get_movie_by_id(movie_id)
        await self.repository.delete_movie(movie_id)

        return movie
