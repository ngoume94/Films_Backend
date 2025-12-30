from database import SessionLocal
from models import Movie, Rating, Tag, Link

db = SessionLocal()

# Tester la recuperation de quelques films
movies = db.query(Movie).limit(10).all()

for movie in movies:
    print(movie.movieId, movie.title, movie.genres)
else:
    print("No movies found.")    
    
## Recuperer les films du genre 'action' limite a 5 films
action_movies = db.query(Movie).filter(Movie.genres.like('%Action%')).limit(5).all()

for movie in action_movies:
    print(f"Action Movie: {movie.movieId} - Title: {movie.title} - Genres: {movie.genres}")
    

## Tester la recuperation de quelques evaluations (ratings)
Ratings = db.query(Rating).limit(5).all()

for rating in Ratings:
    print(f"UserID: {rating.userId} - MovieID: {rating.movieId} - Rating: {rating.rating} - Timestamp: {rating.timestamp}")   
    
 
 ## Recuperer les films dont la note est superieure ou egale a 4 
high_rated_movies = (
    db.query(Movie.title, Rating.rating)
    .join(Rating)
    .filter(Rating.rating >= 4)
    .limit(5)
    .all()
    
)   
print(high_rated_movies)

for title, rating in high_rated_movies:
    print(f"Title: {title} - Rating: {rating}")
    
    
## Recuperer les tags associers aux films 
tags = db.query(Tag).limit(5).all()

for tag in tags:
    print(f"UserID: {tag.userId} - MovieID: {tag.movieId} - Tag: {tag.tag} - Timestamp: {tag.timestamp}")
    
    
## Tester la recuperation des liens (links) des films
links = db.query(Link).limit(5).all()

for link in links:
    print(f"MovieID: {link.movieId} - IMDB ID: {link.imdbId} - TMDB ID: {link.tmdbId}") 
    

## fermeture de la session
db.close()           