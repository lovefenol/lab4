# объединяет два словаря в новый с сохранением порядка ключей
def combine_dicts(d1, d2):
    result = d1.copy()
    result.update(d2)
    return result