from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from core.database import get_db
from schemas import MovieCreateSchema, MovieUpdateSchema
from repositories import MovieRepository
from services import MovieService

router = APIRouter(prefix='/movies', tags = ['movies'])

@router.get("/")
async def get_movies(db: AsyncSession = Depends(get_db)):
    movie_repo = MovieRepository(db)
    movies = await movie_repo.get_all_movies()
    
    return movies


@router.get("/{movie_id}")
async def get_movie(movie_id: int, db: AsyncSession = Depends(get_db)):
    movie_serv = MovieService(db)
    movie = await movie_serv.get_movie_by_id(movie_id)
    
    return movie


@router.post("/")
async def create_movie(movie: MovieCreateSchema, db: AsyncSession = Depends(get_db)):
    movie_repo = MovieRepository(db)
    new_movie = await movie_repo.create_movie(movie.title, movie.director, movie.release_year, movie.duration_minutes, movie.is_deleted)

    return new_movie


@router.patch("/{movie_id}")
async def patch_movie(movie_id: int, movie: MovieUpdateSchema, db: AsyncSession = Depends(get_db)):
    movie_serv = MovieService(db)
    updated_movie = await movie_serv.patch_movie(movie_id, movie.model_dump(exclude_unset=True))

    return updated_movie


@router.delete("/{movie_id}")
async def delete_movie(movie_id: int, db: AsyncSession = Depends(get_db)):
    movie_serv = MovieService(db)
    movie = await movie_serv.delete_movie(movie_id)

    return movie
