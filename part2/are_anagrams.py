# проверяет, являются ли две строки анаграммами
def are_anagrams(a, b):
    first = a.lower()
    second = b.lower()
    return first != second and sorted(first) == sorted(second)