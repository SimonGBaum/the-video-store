from classes.videos import Video

class Customer:
    last_id = 0
    ACCOUNT_TYPES = ('sx', 'px', 'sf', 'pf')
    max_rent = 1
    def __init__(self, id:int,
                 account_type:str,
                 first_name:str,
                 last_name:str,
                 current_video_rentals:list,
                 )-> 'Customer':
        self.id = id
        self.account_type = account_type
        self.first_name = first_name
        self.last_name = last_name
        self.current_video_rentals = current_video_rentals



## Getters and Setters for Customer Class
# Id Getter
    @property
    def id(self):
        return self._id
# Id Setter
    @id.setter
    def id(self, id):
        if not isinstance(id, int) or id < 0:
            raise ValueError(f"{id} must be a positive integer.")
        self._id = id

# Account Type Getter
    @property
    def account_type(self):
        return self._account_type
# Account Type Setter
    @account_type.setter
    def account_type(self, account_type):
        if account_type not in Customer.ACCOUNT_TYPES:
            raise ValueError(f"{account_type} is not in one of the predetermined account types.")
        self._account_type = account_type

# First Name Getter
    @property
    def first_name(self):
        return self._first_name
# First Name Setter
    @first_name.setter
    def first_name(self, first_name):
        if not first_name.isalpha():
            raise ValueError(f"{first_name} must be only letters.")
        self._first_name = first_name

# Last Name Getter
    @property
    def last_name(self):
        return self._last_name
# Last Name Setter
    @last_name.setter
    def last_name(self, last_name):
        if not last_name.isalpha():
            raise ValueError(f"{last_name} must be only letters.")
        self._last_name = last_name

# Current Video Rentals Getter
    @property
    def current_video_rentals(self):
        return self._current_video_rentals
# Current Video Rentals Setter
    @current_video_rentals.setter
    def current_video_rentals(self, current_video_rentals):
        if isinstance(current_video_rentals, list):
            self._current_video_rentals = current_video_rentals
        else:
            self._current_video_rentals = []



## Instance Method for Customer Class
# View Rentals Method
    def view_rentals(self)->str:
        return self._current_video_rentals

# Can Rent Method
    def can_rent(self, video)->bool:
        return len(self.current_video_rentals) < self.max_rent

# Add Rental
    def add_rental(self, video)->None:
        self._current_video_rentals.append(video._title)
        video.decrease_copies()

# Return Rental
    def return_rental(self, video)->None:
        self._current_video_rentals.remove(video.title)
        video.increase_copies()

# Formatted String Method
    def __str__(self):
        return f"{self._id}, {self._account_type}, {self._first_name}, {self._last_name}, {self._current_video_rentals}"
    


## Class Method for Customer Class
# Generate ID Method
    @classmethod
    def generate_id(cls)->None:
        Customer.last_id += 1
        return Customer.last_id

# Create Customer Method
    @classmethod
    def create_customer(cls, customer_info)->'Customer':
        account_code = customer_info["account_type"]
        id = cls.generate_id()
        first_name = customer_info["first_name"]
        last_name = customer_info["last_name"]
        rentals = customer_info["current_video_rentals"]
        current_video_rentals = [title.title() for title in rentals.split("/")] if rentals else []
        return cls(id, account_code, first_name, last_name, current_video_rentals)