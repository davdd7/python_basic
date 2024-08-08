# TODO здесь писать код

class MyDict(dict):

    def get(self, key, default=0):
        return super().get(key, default)


a = dict()
print(a.get('m'))

b = MyDict()
print(b.get('l'))
