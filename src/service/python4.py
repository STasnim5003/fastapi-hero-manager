person={"name":"Toma", "age":35}
print(person["name"])
person["job"]= "dev"
print(person)

class playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def addsong(self, song):
       self.songs.append(song)


    def removesong(self, song):
      if song in self.songs:
       self.songs.remove(song)
       print(f"Remove: {song}")

    def showsong(self):
     print(f"playlist {self.name}:")
     for song in self.songs:
        print(song)

playlist = playlist("Favorites")
playlist.addsong("Bohemian Rhapsody")
playlist.addsong("Stairway to Heaven")
playlist.showsong()
