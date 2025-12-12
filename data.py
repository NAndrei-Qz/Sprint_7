class TestData:
    LOGIN = "fury_cura14"
    PASSWORD = "315478_MS-@y"
    FIRST_NAME = "Бибиджон"

    ORDER_DATA = {
        "firstName": "Kiborg",
        "lastName": "Ubiyca",
        "address": "Mansion, 2nd floor",
        "metroStation": 18,
        "phone": "+7 999 777 77 77",
        "rentTime": 3,
        "deliveryDate": "2025-12-01",
        "comment": "Cash, 5000",
        "color": []
    }

    RESPONSE_200 = '{"ok":true}'
    RESPONSE_400_CREATE = "Недостаточно данных для создания учетной записи"
    RESPONSE_400_LOGIN = "Недостаточно данных для входа"
    RESPONSE_404 = "Учетная запись не найдена"
    RESPONSE_409 = "Этот логин уже используется. Попробуйте другой."
