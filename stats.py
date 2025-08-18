from ctypes import POINTER
from xml.etree.ElementTree import tostring


def count_words(book):
    return len(book.split())



def count_chars(book):
    counted = {}
    for char in book:
        char = char.lower()
        if char in counted:
            counted[char] += 1
        else:
            counted[char] = 1
    return counted


def sort_on(items):
    return items["num"]


def sort_count(counted):
    sorted_dict = []
    for key in counted:
        if key.isalpha():
            new_dict = {}
            new_dict["char"] = key
            new_dict["num"] = int(counted[key])
            sorted_dict.append(new_dict)
    sorted_dict.sort(reverse=True, key=sort_on)
    return sorted_dict
