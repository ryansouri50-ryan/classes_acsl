class Book:
    def __init__(self,name,year:int,pages:int,author:str)->None:
        pass
        self.name=name
        self.year=year
        self.pages=pages
        self.author=author
    @property
    def name(self):
        
        return self._name
    @name.setter
    def name(self,value):
        if len(value)>50:

            self.name==value
    @property
    #This returns the year when called
    def year(self)->int:
        return self._year
    #This validates the year
    @year.setter
    def year(self,value:int):
        if not isinstance(year,int):
            raise TypeError("Year is not an integer")
        elif value>2026:
            print("Is this book from the future or something")
            raise ValueError
        else:
            self._year=value


    @property
    def pages(self)->int:
        return self._pages
    @pages.setter
    def pages(self,value:int):
        if not isinstance(pages,int):
            raise TypeError("Amount of pages has to be an integer")
        elif value>10000:
            raise ValueError("Too many pages!")
        else:
            self._pages=value
    @property
    def author(self)->str:
        return self._author
    def __str__(self):
        return "Book"
"""Format is name,year,pages,author"""
#book1 and book2 are instances of the book class
#book1=Book()
#book2=Book()    
    