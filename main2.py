import types

def flat_generator(list_of_lists):
    for sublist in list_of_lists:
        print(f'Обрабатываем подсписок: {sublist}')
        for item in sublist:
             yield item

def test_2():
    print('\nНачало теста')

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        print(f'Сравниваем: {flat_iterator_item} с {check_item}')
        assert flat_iterator_item == check_item

    print("\nПроверяем преобразования в список:")
    result = list(flat_generator(list_of_lists_1))
    print(f'Результат: {result}')
    assert result == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    print('\nПроверка типа генератора:')
    gen = flat_generator(list_of_lists_1)
    print(f'Тип объекта: {type(gen)}')
    assert isinstance(gen, types.GeneratorType)

    print('\nТест пройден')


if __name__ == '__main__':
    test_2()
