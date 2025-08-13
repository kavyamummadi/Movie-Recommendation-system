import streamlit as st
import pickle
import requests
import streamlit.components.v1 as components



st.set_page_config(page_title="Movie Recommender App", layout="wide")

st.markdown(
    """
    <style>
    html, body, .stApp {
        height: 100%;
        width: 100%;
        background-image: url("https://sdmntprnorthcentralus.oaiusercontent.com/files/00000000-2db4-622f-81c2-0928848b56bb/raw?se=2025-04-26T05%3A11%3A21Z&sp=r&sv=2024-08-04&sr=b&scid=da0a0983-f6ee-5511-a937-582d5ad7beab&skoid=fa7966e7-f8ea-483c-919a-13acfd61d696&sktid=a48cca56-e6da-484e-a814-9c849652bcb3&skt=2025-04-26T04%3A05%3A27Z&ske=2025-04-27T04%3A05%3A27Z&sks=b&skv=2024-08-04&sig=trMIUXemOwF6Ehag76UyQL1MYmwy%2B3VemPPeCd%2B0sXI%3D");
        background-size: 100%, 100%;
        background-repeat: no-repeat;
        background-position: center;
        background-attachment: fixed;
    }
    """,
    unsafe_allow_html=True
)

# Inject custom CSS using markdown



movies = pickle.load(open("movies_list.pkl","rb"))
similarity = pickle.load(open("similarity.pkl", 'rb'))
movies_list=movies['title'].values

st.header("🎬 Movie Recommender System 🎥")

def fetch_poster(movie_title):
    api_key = '49bb069'
    url = f"http://www.omdbapi.com/?t={movie_title}&apikey=49bb069"
    response = requests.get(url)
    data = response.json()
    poster_url = data.get('Poster')
    if poster_url and poster_url != "N/A":
        return poster_url
    else:
        return "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQRGt5q4dASTpkq_ZdNc9ELqCPmxRvtfqmV0w&s"

        # Hardcoded IMDb IDs for carousel display (just as demo)
imageUrls = [
    fetch_poster(4),  # The Shawshank Redemption
    fetch_poster(18),  # Avengers: Endgame
    fetch_poster(20),  # Forrest Gump
    fetch_poster(40),  # The Matrix
    fetch_poster(60),  # Inception
    fetch_poster(80),  # The Dark Knight
    fetch_poster(100),  # Titanic
    fetch_poster(120),  # Back to the Future
    fetch_poster(140),  # The Silence of the Lambs
    fetch_poster(160)   # LOTR: The Return of the King
]

# Load carousel component
imageCarouselComponent = components.declare_component("image-carousel-component", path="frontend/public")

# Display the carousel
imageCarouselComponent(imageUrls=imageUrls, height=200)





selectvalue=st.selectbox("Select movie from dropdown", movies_list)

def recommend(movie):
    index=movies[movies['title']==movie].index[0]
    distance = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda vector:vector[1])
    recommend_movie=[]
    recommended_movie_posters = []
    for i in distance[1:6]:
        movies_id=movies.iloc[i[0]].id
        recommend_movie.append(movies.iloc[i[0]].title)
        recommended_movie_posters.append(fetch_poster(movies.iloc[i[0]].title))

    return recommend_movie,recommended_movie_posters


if st.button("Show Recommend"):
    movie_name,recommended_movie_posters = recommend(selectvalue)
    col1,col2,col3,col4,col5=st.columns(5)
    with col1:
        st.text(movie_name[0])
        st.image(recommended_movie_posters[0])
 
    with col2:
        st.text(movie_name[1])
        st.image(recommended_movie_posters[1])
    
    with col3:
        st.text(movie_name[2])
        st.image(recommended_movie_posters[2])
        
    with col4:
        st.text(movie_name[3])
        st.image(recommended_movie_posters[3])
        
    with col5:
        st.text(movie_name[4])
        st.image(recommended_movie_posters[4])
