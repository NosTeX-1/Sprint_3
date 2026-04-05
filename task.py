import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

#_______1. Напиши геттеры____________
    @property
    def name_items(self):
        return 'чек', self.__name_items

    @property
    def number_items(self):
        return 'кол-во товаров', self.__number_items

#______2. Добавь товар в чек________

    def add_item_to_cheque(self, name):

        try:
            if len(name) == 0 or len(name) > 40:
                raise ValueError(f'Нельзя добавить товар {name}, если в его названии нет символов или их больше 40')
            elif name not in self.__item_price:
                raise NameError(f'Позиция {name} отсутствует в товарном справочнике')
            else:
                self.__name_items.append(name)
                self.__number_items += 1
        except Exception as e:
            print(e)

#_______3. Удали товар из чека____________
    def delete_item_from_check(self, name):

       try:
            if name not in self.__name_items:
                raise NameError(f'Позиция {name} отсутствует в чеке')
            else:
                self.__name_items.remove(name)
                self.__number_items -= 1
       except Exception as e:
            print(e)

#______4. Посчитай общую стоимость товаров_________

    def check_amount(self):
        total = sum(self.__item_price[name] for name in self.__name_items)

        if self.__number_items > 10:
            total = int(total * 0.90)

        return (f'Общая сумма товаров = {total}')

#_________5. Вычисли НДС для товаров со ставкой 20%______

    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        for name in self.__name_items:
            if self.__tax_rate.get(name) == 20:
                twenty_percent_tax.append(name)

        total = []
        for name in twenty_percent_tax:
            total.append(self.__item_price[name])

        print(f'Товары с НДС 20%: {twenty_percent_tax}, их суммы составляют: {total}')

        sum_nds_20 = sum(total)

        if self.__number_items > 10:
            sum_nds_20 = sum_nds_20 * 0.9

        return (f'Сумма товаров с максимольной НДС составляет: {sum_nds_20 * 0.2}')

# __________6. Вычисли НДС для товаров со ставкой 10%___________________

    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        for name in self.__name_items:
            if self.__tax_rate.get(name) == 10:
                ten_percent_tax.append(name)

        total = []
        for name in ten_percent_tax:
            total.append(self.__item_price[name])

        print(f'Товары с НДС 10%: {ten_percent_tax}, их суммы составляют: {total}')

        sum_nds_10 = sum(total)

        if self.__number_items > 10:
            sum_nds_10 = sum_nds_10 * 0.9

        return (f'Сумма товаров с максимольной НДС составляет: {sum_nds_10 * 0.2}')

#__________7. Посчитай общую сумму налогов_____
    def totat_tax(self):
        sum_nds_all = self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()
        return (f'Общая сумма НДС составляет: {sum_nds_all}')

#_______8. Верни номер телефона покупателя_______
    @staticmethod
    def get_telephone_number(telephone_number):
        try:
            if not isinstance(telephone_number, int):
                raise ValueError('Необходимо ввести цифры')
            elif len(str(telephone_number)) != 10:
                raise ValueError('Необходимо ввести 10 цифр после "+7"')
            else:
                return f'+7{telephone_number}'
        except Exception as e:
            print(e)

cashier = OnlineSalesRegisterCollector()

cashier.add_item_to_cheque('1')
cashier.add_item_to_cheque('1' * 41)
cashier.add_item_to_cheque('печенье')
cashier.add_item_to_cheque('кола')
cashier.delete_item_from_check('печенье')
cashier.delete_item_from_check('кола')
for i in range(10):
    cashier.add_item_to_cheque('молоко')
for i in range(10):
    cashier.add_item_to_cheque('кола')

print(cashier.number_items)
print(cashier.name_items)
print(cashier.check_amount())
print('*' * 30, 'Проверка 5 задания', '*' *30)
print(cashier.ten_percent_tax_calculation())
print('*' * 30, 'Проверка 6 задания', '*' *30)
print(cashier.twenty_percent_tax_calculation())
print('*' * 30, 'Проверка 7 задания', '*' *30)
print(cashier.totat_tax())
print('*' * 30, 'Проверка 8 задания', '*' *30)
print(cashier.get_telephone_number(9874838475))

# в8 задании заметил косячок: Если в аргументе больше 10 символов, выводится исключение ValueError с текстом 'Необходимо ввести 10 цифр после "+7"';
# Предполагаю должно быть не просто "больше 10 символов" а, не равно 10!!! Иначе программа проглотит, например, 7 символов

