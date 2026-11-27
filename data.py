"""Barcha mavzular shu yerda. Yangi mavzu qo'shish uchun bitta qator yozing."""


def mavzu(nomi, turi, tavsif, misol, natija):
    return {"nomi": nomi, "turi": turi, "tavsif": tavsif,
            "misol": misol, "natija": natija}


MAVZULAR = {
    # ---------- Funksiyalar ----------
    "print": mavzu("print()", "Funksiya",
        "Ma'lumotni ekranga chiqaradi. sep - ajratgich, end - qator oxiri.",
        'print("Salom", "dunyo", sep=", ")', "Salom, dunyo"),
    "input": mavzu("input()", "Funksiya",
        "Foydalanuvchidan matn oladi. Natija doim str bo'ladi.",
        'ism = input("Ismingiz: ")\nprint("Salom,", ism)',
        "Ismingiz: Ali\nSalom, Ali"),
    "len": mavzu("len()", "Funksiya",
        "Elementlar yoki belgilar sonini qaytaradi.",
        'print(len("Python"))', "6"),
    "range": mavzu("range()", "Funksiya",
        "Sonlar ketma-ketligini yaratadi. Oxirgi son kirmaydi.",
        "print(list(range(1, 5)))", "[1, 2, 3, 4]"),
    "type": mavzu("type()", "Funksiya",
        "Qiymatning turini ko'rsatadi.",
        "print(type(3.5))", "<class 'float'>"),
    "sum": mavzu("sum()", "Funksiya",
        "Sonlar yig'indisini hisoblaydi.",
        "print(sum([1, 2, 3]))", "6"),
    # ---------- Ma'lumot turlari ----------
    "int": mavzu("int", "Ma'lumot turi",
        "Butun son. int() matnni songa aylantiradi.",
        'print(int("7") + 3)', "10"),
    "float": mavzu("float", "Ma'lumot turi",
        "Kasr son.",
        "print(7 / 2)", "3.5"),
    "str": mavzu("str", "Ma'lumot turi",
        "Matn. O'zgarmas (immutable) tur.",
        'print("python".upper())', "PYTHON"),
    "bool": mavzu("bool", "Ma'lumot turi",
        "Mantiqiy qiymat: True yoki False.",
        "print(5 > 3)", "True"),
    "list": mavzu("list", "Ma'lumot turi",
        "Tartibli va o'zgaruvchan ro'yxat.",
        "a = [1, 2]\na.append(3)\nprint(a)", "[1, 2, 3]"),
    "tuple": mavzu("tuple", "Ma'lumot turi",
        "Tartibli, lekin o'zgarmas to'plam.",
        "nuqta = (4, 5)\nprint(nuqta[0])", "4"),
    "dict": mavzu("dict", "Ma'lumot turi",
        "Kalit va qiymat juftliklari (lug'at).",
        'yosh = {"Ali": 20}\nprint(yosh["Ali"])', "20"),
    "set": mavzu("set", "Ma'lumot turi",
        "Takrorlanmas elementlar to'plami.",
        "print(len({1, 1, 2}))", "2"),
}


def qidir(sorov):
    """'print', 'print()' yoki 'PRINT' - hammasi topiladi."""
    return sorov.strip().lower().removesuffix("()")
