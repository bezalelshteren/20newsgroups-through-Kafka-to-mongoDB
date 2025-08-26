from app_produser.data.data_reader import interesting_cats,not_interesting_cats,fetch_20newsgroups


class Data_manager:
    _offset = 0

    def __init__(self):
        self.data_interesting = None
        self.data_not_interesting = None

    def read_the_data(self):
        newsgroups_interesting = fetch_20newsgroups(subset='all', categories=interesting_cats)
        newsgroups_not_interesting = fetch_20newsgroups(subset='all', categories=not_interesting_cats)
        self.data_not_interesting =  newsgroups_not_interesting.data[self._offset:self._offset+10]
        self.data_interesting = newsgroups_interesting.data[self._offset:self._offset+10]
        self._offset += 10
        return self.data_interesting ,self.data_not_interesting

r = Data_manager()
r.read_the_data()