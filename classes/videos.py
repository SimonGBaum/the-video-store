class Video:

    def __init__(self, title:str,
                rating:str,
                release_year:int,
                copies_available:int,
                ) -> 'Video':
        self.title = title
        self.rating = rating
        self.release_year = release_year
        self.copies_available = copies_available

    
    
## Getters and Setters for Video Class
# Titles Getter
    @property
    def title(self):
        return self._title
# Titles setter
    @title.setter
    def title(self, title):
        if not isinstance(title, str) or len(title) == 0:
            raise ValueError(f"{title} must be a string and contain at least one character.")
        self._title = title.title()

# Rating Getter
    @property
    def rating(self):
        return self._rating
# Rating setter
    @rating.setter
    def rating(self, rating):
        if not isinstance(rating, str) or len(rating) == 0:
            raise ValueError(f"{rating} must be a string and contain at least one character.")
        self._rating = rating.upper()

# Release Year Getter
    @property
    def release_year(self):
        return self._release_year
# Release Year setter
    @release_year.setter
    def release_year(self, release_year):
        if not isinstance(release_year, int) or release_year < 0:
            raise ValueError(f"{release_year} must be a positive integer.")
        self._release_year = release_year
    
# Copies Available Getter
    @property
    def copies_available(self):
        return self._copies_available
# Copies Available Setter
    @copies_available.setter
    def copies_available(self, copies_available):
        if not isinstance(copies_available, int) or copies_available < 0:
            raise ValueError(f"{copies_available} must be a positive integer.")
        self._copies_available = copies_available


## Instance Methods for Video Class
# Decrease Copies Method
    def decrease_copies(self)->None:
        if self._copies_available == 0:
            raise ValueError("There are not copies available.")
        elif self._copies_available > 0:
            self._copies_available -= 1
    
# Increase Copies Method
    def increase_copies(self)->None:
        self._copies_available += 1
    
# Formatted String Method
    def __str__(self):
        return f"{self.title} ({self.release_year}) - {self.rating} - {self.copies_available} copies available."


    
## Class Method for Video Class
# Create Video Method
    @classmethod
    def create_video(cls, video_dict)->'Video':
        title = video_dict["title"]
        rating = video_dict["rating"]
        release_year = int(video_dict["release_year"])
        copies_available = int(video_dict["copies_available"])
        return cls(title, rating, release_year, copies_available)







        
        
        
    
    