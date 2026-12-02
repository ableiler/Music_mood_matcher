
from dataclasses import dataclass
from drafter import *

set_website_title("Music Mood Matcher")
set_site_information(
    author="Ayden Bleiler",
    description="To help you find music based on your mood.",
    sources="Thanks to the Drafter docs and my study group.",
    planning=["plan.pdf", "design.pdf"],
    links=["https://github.com/ableiler/Music_mood_matcher"]
)
hide_debug_information()
set_website_framed(False)

@dataclass
class Song:
    title: str
    artist: str
    genre: str
    mood: str
    link: str

@dataclass
class State:
    mood: str
    genre: str
    num_songs: str
    songs: list[Song]
    favorites: list[Song]
    selected_song_title: str

@route
def index(state: State) -> Page:
    """Displays the homepage and welcomes users to the Music Mood Matcher."""
    return Page(state, [
        Header("Welcome to the Music Mood Matcher! 🎶"),
        "Find the perfect songs based on your current mood and favorite genre.",
        Button("Get Started", "select_mood")
    ])

@route
def select_mood(state: State) -> Page:
    """Allows users to select their current mood."""
    return Page(state, [
        Header("Select Your Mood"),
        "Choose your current mood:",
        SelectBox("mood", ["Happy", "Sad", "Relaxed", "Energetic"]),
        Button("Next: Choose Genre", "select_genre")
    ])

@route
def select_genre(state: State, mood: str) -> Page:
    """Allows users to choose their preferred music genre and how many songs they want."""
    state.mood = mood
    return Page(state, [
        Header("Select Your Genre & Quantity"),
        "Choose your favorite genre:",
        SelectBox("genre", ["Pop", "Rap", "R&B", "Rock"]),
        "How many songs do you want? (Enter 1, 2, 3, 4, or 5)",
        TextBox("num_songs", "3"),
        Button("Get Recommendations", "get_recommendations")
    ])

@route
def get_recommendations(state: State, genre: str, num_songs: str) -> Page:
    """Filters the song list based on the user's selected mood and genre."""
    
    state.genre = genre
    state.num_songs = num_songs
    
    # Determine the limit using pure string comparisons without converting to int
    limit = 3
    if state.num_songs == "1":
        limit = 1
    elif state.num_songs == "2":
        limit = 2
    elif state.num_songs == "3":
        limit = 3
    elif state.num_songs == "4":
        limit = 4
    elif state.num_songs == "5":
        limit = 5

    matched_songs = []
    
    # Loop to iterate over the list of dataclass instances and filter
    for song in state.songs:
        if song.mood.lower() == state.mood.lower() and song.genre.lower() == state.genre.lower():
            if len(matched_songs) < limit:
                matched_songs.append(song)
    
    components = [Header("Your Song Recommendations")]
    
    if not matched_songs:
        components.append("No songs matched your exact criteria. Try going back and choosing different options!")
    else:
        for song in matched_songs:
            components.append(song.title + " by " + song.artist)
            components.append("Genre: " + song.genre + " | Mood: " + song.mood)
            components.append(Link("Listen Here", song.link))
            components.append(Button(
                "Add to Favorites",
                "add_favorite",
                [("selected_song_title", song.title)]
            ))
            
    components.append(Button("View Favorites", "view_favorites"))
    components.append(Button("Start Over", "index"))
    
    return Page(state, components)

@route
def add_favorite(state: State, selected_song_title: str) -> Page:
    """Adds a selected song to the user's favorites list."""
    state.selected_song_title = selected_song_title
    for song in state.songs:
        if song.title == state.selected_song_title:
            if song not in state.favorites:
                state.favorites.append(song)
    return view_favorites(state)

@route
def view_favorites(state: State) -> Page:
    """Displays all songs the user has saved as favorites."""
    components = [Header("Your Favorite Songs")]
    
    if not state.favorites:
        components.append("You haven't saved any favorites yet.")
    else:
        for song in state.favorites:
            components.append(song.title + " by " + song.artist)
            components.append(Button(
                "Remove",
                "remove_favorite",
                [("selected_song_title", song.title)]
            ))
    
    components.append(Button("Return Home", "index"))
    return Page(state, components)

@route
def remove_favorite(state: State, selected_song_title: str) -> Page:
    """Removes a selected song from the favorites list."""
    state.selected_song_title = selected_song_title
    state.favorites = [song for song in state.favorites if song.title != state.selected_song_title]
    return view_favorites(state)

# Initial global data objects
initial_songs = [
    Song("Blinding Lights", "The Weeknd", "Pop", "Energetic", "https://www.youtube.com/watch?v=fHI8X4OXluQ"),
    Song("Someone Like You", "Adele", "Pop", "Sad", "https://www.youtube.com/watch?v=hLQl3WQQoQ0"),
    Song("Levitating", "Dua Lipa", "Pop", "Happy", "https://www.youtube.com/watch?v=TUVcZfQe-Kw"),
    Song("drivers license", "Olivia Rodrigo", "Pop", "Sad", "https://www.youtube.com/watch?v=ZmDBbnmKpqQ"),
    Song("Watermelon Sugar", "Harry Styles", "Pop", "Happy", "https://www.youtube.com/watch?v=E07s5ZYygMg"),
    Song("Save Your Tears", "The Weeknd", "Pop", "Sad", "https://www.youtube.com/watch?v=XXYlFuWEuKI"),
    Song("HUMBLE.", "Kendrick Lamar", "Rap", "Energetic", "https://www.youtube.com/watch?v=tvTRZJ-4EyI"),
    Song("No Role Modelz", "J. Cole", "Rap", "Relaxed", "https://www.youtube.com/watch?v=8HBcV0MtAQg"),
    Song("SICKO MODE", "Travis Scott", "Rap", "Energetic", "https://www.youtube.com/watch?v=6ONRf7h3Mdk"),
    Song("Sunflower", "Post Malone", "Rap", "Happy", "https://www.youtube.com/watch?v=ApXoWvfEYVU"),
    Song("Lucid Dreams", "Juice WRLD", "Rap", "Sad", "https://www.youtube.com/watch?v=mzB1VGEGcSU"),
    Song("Alright", "Kendrick Lamar", "Rap", "Happy", "https://www.youtube.com/watch?v=Z-48u_uWMHY"),
    Song("Pink + White", "Frank Ocean", "R&B", "Relaxed", "https://www.youtube.com/watch?v=uzS3WG6__G4"),
    Song("Best Part", "Daniel Caesar", "R&B", "Happy", "https://www.youtube.com/watch?v=vBy7FaapGRo"),
    Song("Get You", "Daniel Caesar", "R&B", "Relaxed", "https://www.youtube.com/watch?v=xyUQKDE57Ag"),
    Song("Snooze", "SZA", "R&B", "Relaxed", "https://www.youtube.com/watch?v=LDY_XyxBu8A"),
    Song("Good Days", "SZA", "R&B", "Happy", "https://www.youtube.com/watch?v=oh64haEP9g8"),
    Song("Nobody Gets Me", "SZA", "R&B", "Sad", "https://www.youtube.com/watch?v=NNd_ufPG3x4"),
    Song("Numb", "Linkin Park", "Rock", "Energetic", "https://www.youtube.com/watch?v=kXYiU_JCYtU"),
    Song("The Night We Met", "Lord Huron", "Rock", "Sad", "https://www.youtube.com/watch?v=KtlgYxa6BMU"),
    Song("Mr. Brightside", "The Killers", "Rock", "Energetic", "https://www.youtube.com/watch?v=gGdGFtwCNBE"),
    Song("Counting Stars", "OneRepublic", "Rock", "Happy", "https://www.youtube.com/watch?v=hT_nvWreIhg"),
    Song("Yellow", "Coldplay", "Rock", "Relaxed", "https://www.youtube.com/watch?v=yKNxeF4KMsY"),
    Song("Boulevard of Broken Dreams", "Green Day", "Rock", "Sad", "https://www.youtube.com/watch?v=Soa3gO7tL-c"),
    Song("Viva La Vida", "Coldplay", "Rock", "Happy", "https://www.youtube.com/watch?v=dvgZkm1xWPE")
]

start_server(
    State(
        "Happy",
        "Pop",
        "3",
        initial_songs,
        [],
        ""
    )
)

