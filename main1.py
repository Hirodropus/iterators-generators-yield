class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list

    def __iter__(self):
        self.outer_cursor = 0
        self.inner_cursor = 0
        print('Начнем')
        return self

    def __next__(self):
        print(f'список {self.outer_cursor}, элемент {self.inner_cursor}')

        if self.outer_cursor >= len(self.list_of_list):
            print('Все пройдено — StopIteration')
            raise StopIteration

        current_list = self.list_of_list[self.outer_cursor]

        if self.inner_cursor < len(current_list):
            item = current_list[self.inner_cursor]
            print(f'Возвращаем: {item}')
            self.inner_cursor += 1
            return item
        else:
            self.outer_cursor += 1
            self.inner_cursor = 0
            print('\nИдем дальше')
            return self.__next__()


def test_1():
    print('Начало теста')
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        print(f'Должно быть: {check_item} | Получили: {flat_iterator_item}')
        assert flat_iterator_item == check_item

    result = list(FlatIterator(list_of_lists_1))
    print('Результат:', result)
    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    print('Окончание теста')


if __name__ == '__main__':
    test_1()