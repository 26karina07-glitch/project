from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'cosmetics_secret_key'

MOCK_DATA = {
    'categories': [
        {'id': 1, 'category_name': 'Догляд за обличчям', 'description': 'Креми, сироватки, маски та засоби для очищення'},
        {'id': 2, 'category_name': 'Догляд за тілом', 'description': 'Креми, лосьйони, гелі для душу та скраби'},
        {'id': 3, 'category_name': 'Декоративна косметика', 'description': 'Туш, помада, тональні засоби, пудра та тіні'},
        {'id': 4, 'category_name': 'Парфумерія', 'description': 'Туалетна та парфумована вода, дезодоранти'},
        {'id': 5, 'category_name': 'Догляд за волоссям', 'description': 'Шампуні, кондиціонери, маски та олії для волосся'},
        {'id': 6, 'category_name': 'Догляд за руками та нігтями', 'description': 'Креми для рук, лаки та засоби для манікюру'}
    ],
    'products': [
        {'id': 1, 'name': 'Зволожувальний крем для обличчя', 'brand': 'Nivea', 'category': 'Догляд за обличчям', 'price': 189.00, 'stock_quantity': 45, 'volume_ml': 50, 'expiration_date': '2028-03-01'},
        {'id': 2, 'name': 'Міцелярна вода', 'brand': 'Garnier', 'category': 'Догляд за обличчям', 'price': 149.00, 'stock_quantity': 60, 'volume_ml': 400, 'expiration_date': '2028-06-15'},
        {'id': 3, 'name': 'Сироватка з вітаміном С', 'brand': 'The Ordinary', 'category': 'Догляд за обличчям', 'price': 420.00, 'stock_quantity': 25, 'volume_ml': 30, 'expiration_date': '2027-09-30'},
        {'id': 4, 'name': 'Гель для вмивання', 'brand': 'CeraVe', 'category': 'Догляд за обличчям', 'price': 395.00, 'stock_quantity': 30, 'volume_ml': 236, 'expiration_date': '2027-11-20'},
        {'id': 5, 'name': 'Нічна маска для обличчя', 'brand': 'Laneige', 'category': 'Догляд за обличчям', 'price': 780.00, 'stock_quantity': 12, 'volume_ml': 70, 'expiration_date': '2026-12-27'},
        {'id': 6, 'name': 'Крем для тіла', 'brand': 'Dove', 'category': 'Догляд за тілом', 'price': 135.00, 'stock_quantity': 50, 'volume_ml': 250, 'expiration_date': '2028-01-10'},
        {'id': 7, 'name': 'Гель для душу', 'brand': 'Palmolive', 'category': 'Догляд за тілом', 'price': 99.00, 'stock_quantity': 80, 'volume_ml': 500, 'expiration_date': '2028-05-05'},
        {'id': 8, 'name': 'Скраб для тіла', 'brand': 'Garnier', 'category': 'Догляд за тілом', 'price': 210.00, 'stock_quantity': 20, 'volume_ml': 200, 'expiration_date': '2027-08-12'},
        {'id': 9, 'name': 'Лосьйон для тіла', 'brand': 'Nivea', 'category': 'Догляд за тілом', 'price': 175.00, 'stock_quantity': 35, 'volume_ml': 400, 'expiration_date': '2027-01-07'},
        {'id': 10, 'name': 'Туш для вій', 'brand': 'Maybelline', 'category': 'Декоративна косметика', 'price': 349.00, 'stock_quantity': 40, 'volume_ml': 10, 'expiration_date': '2027-10-01'},
        {'id': 11, 'name': 'Помада матова', 'brand': 'Revlon', 'category': 'Декоративна косметика', 'price': 289.00, 'stock_quantity': 38, 'volume_ml': None, 'expiration_date': '2028-02-14'},
        {'id': 12, 'name': 'Тональний крем', 'brand': 'Maybelline', 'category': 'Декоративна косметика', 'price': 399.00, 'stock_quantity': 28, 'volume_ml': 30, 'expiration_date': '2027-12-31'},
        {'id': 13, 'name': 'Пудра компактна', 'brand': 'Max Factor', 'category': 'Декоративна косметика', 'price': 365.00, 'stock_quantity': 22, 'volume_ml': None, 'expiration_date': '2028-04-20'},
        {'id': 14, 'name': 'Палетка тіней', 'brand': 'Essence', 'category': 'Декоративна косметика', 'price': 259.00, 'stock_quantity': 15, 'volume_ml': None, 'expiration_date': '2028-07-01'},
        {'id': 15, 'name': 'Туалетна вода жіноча', 'brand': 'Avon', 'category': 'Парфумерія', 'price': 599.00, 'stock_quantity': 18, 'volume_ml': 50, 'expiration_date': '2029-12-31'},
        {'id': 16, 'name': 'Парфумована вода чоловіча', 'brand': 'Adidas', 'category': 'Парфумерія', 'price': 450.00, 'stock_quantity': 14, 'volume_ml': 100, 'expiration_date': '2029-06-30'},
        {'id': 17, 'name': 'Дезодорант-спрей', 'brand': 'Rexona', 'category': 'Парфумерія', 'price': 119.00, 'stock_quantity': 70, 'volume_ml': 150, 'expiration_date': '2028-09-09'},
        {'id': 18, 'name': 'Шампунь відновлювальний', 'brand': 'Pantene', 'category': 'Догляд за волоссям', 'price': 165.00, 'stock_quantity': 55, 'volume_ml': 400, 'expiration_date': '2028-03-18'},
        {'id': 19, 'name': 'Кондиціонер для волосся', 'brand': 'Pantene', 'category': 'Догляд за волоссям', 'price': 159.00, 'stock_quantity': 48, 'volume_ml': 360, 'expiration_date': '2028-03-18'},
        {'id': 20, 'name': 'Маска для волосся', 'brand': 'Elseve', 'category': 'Догляд за волоссям', 'price': 189.00, 'stock_quantity': 33, 'volume_ml': 300, 'expiration_date': '2026-12-22'},
        {'id': 21, 'name': 'Олія для волосся', 'brand': 'Gliss Kur', 'category': 'Догляд за волоссям', 'price': 245.00, 'stock_quantity': 17, 'volume_ml': 100, 'expiration_date': '2027-10-10'},
        {'id': 22, 'name': 'Крем для рук', 'brand': 'Nivea', 'category': 'Догляд за руками та нігтями', 'price': 89.00, 'stock_quantity': 90, 'volume_ml': 75, 'expiration_date': '2028-02-02'},
        {'id': 23, 'name': 'Лак для нігтів', 'brand': 'Essie', 'category': 'Догляд за руками та нігтями', 'price': 199.00, 'stock_quantity': 42, 'volume_ml': 13, 'expiration_date': '2028-11-11'},
        {'id': 24, 'name': 'Засіб для зняття лаку', 'brand': 'Eveline', 'category': 'Догляд за руками та нігтями', 'price': 79.00, 'stock_quantity': 60, 'volume_ml': 100, 'expiration_date': '2027-07-07'}
    ],
    'customers': [
        {'id': 1, 'first_name': 'Дмитро', 'last_name': 'Петренко', 'phone': '+380671110001', 'email': 'petrenko@mail.ua', 'discount_card': 'DC-1001'},
        {'id': 2, 'first_name': 'Володимир', 'last_name': 'Лисенко', 'phone': '+380671110002', 'email': 'lysenko@mail.ua', 'discount_card': None},
        {'id': 3, 'first_name': 'Тетяна', 'last_name': 'Савченко', 'phone': '+380671110003', 'email': 'savchenko@mail.ua', 'discount_card': 'DC-1003'},
        {'id': 4, 'first_name': 'Світлана', 'last_name': 'Гончаренко', 'phone': '+380671110004', 'email': 'honcharenko@mail.ua', 'discount_card': 'DC-1004'},
        {'id': 5, 'first_name': 'Олександр', 'last_name': 'Мельничук', 'phone': '+380671110005', 'email': None, 'discount_card': None},
        {'id': 6, 'first_name': 'Оксана', 'last_name': 'Кравець', 'phone': '+380671110006', 'email': 'kravets@mail.ua', 'discount_card': 'DC-1006'},
        {'id': 7, 'first_name': 'Юрій', 'last_name': 'Руденко', 'phone': '+380671110007', 'email': None, 'discount_card': None},
        {'id': 8, 'first_name': 'Людмила', 'last_name': 'Яковенко', 'phone': '+380671110008', 'email': 'yakovenko@mail.ua', 'discount_card': 'DC-1008'},
        {'id': 9, 'first_name': 'Артем', 'last_name': 'Ковальчук', 'phone': '+380671110009', 'email': 'kovalchuk@mail.ua', 'discount_card': None},
        {'id': 10, 'first_name': 'Ірина', 'last_name': 'Шевчук', 'phone': '+380671110010', 'email': 'shevchuk@mail.ua', 'discount_card': 'DC-1010'},
        {'id': 11, 'first_name': 'Валентина', 'last_name': 'Поліщук', 'phone': '+380671110011', 'email': None, 'discount_card': 'DC-1011'},
        {'id': 12, 'first_name': 'Наталія', 'last_name': 'Бойко', 'phone': '+380671110012', 'email': 'boyko@mail.ua', 'discount_card': None}
    ],
    'employees': [
        {'id': 1, 'first_name': 'Олена', 'last_name': 'Шевченко', 'position': 'Адміністратор', 'phone': '+380501000001'},
        {'id': 2, 'first_name': 'Марія', 'last_name': 'Бондаренко', 'position': 'Продавець-консультант', 'phone': '+380501000002'},
        {'id': 3, 'first_name': 'Ірина', 'last_name': 'Ткаченко', 'position': 'Продавець-консультант', 'phone': '+380501000003'},
        {'id': 4, 'first_name': 'Олексій', 'last_name': 'Кравченко', 'position': 'Продавець-консультант', 'phone': '+380501000004'},
        {'id': 5, 'first_name': 'Наталія', 'last_name': 'Мельник', 'position': 'Касир', 'phone': '+380501000005'},
        {'id': 6, 'first_name': 'Андрій', 'last_name': 'Савчук', 'position': 'Менеджер із закупівель', 'phone': '+380501000006'}
    ],
    'suppliers': [
        {'id': 1, 'company_name': 'Бьюті Опт', 'contact_person': 'Ірина Коваленко', 'phone': '+380442001001', 'email': 'sales@beautyopt.ua'},
        {'id': 2, 'company_name': 'КосмоЛогістик', 'contact_person': 'Олег Мельник', 'phone': '+380442001002', 'email': 'order@cosmologistic.ua'},
        {'id': 3, 'company_name': 'Ліра Дистрибуція', 'contact_person': 'Світлана Гринь', 'phone': '+380442001003', 'email': 'info@lira-distr.ua'},
        {'id': 4, 'company_name': 'Глем Трейд', 'contact_person': 'Андрій Остапенко', 'phone': '+380442001004', 'email': 'manager@glemtrade.ua'},
        {'id': 5, 'company_name': 'Еко Бьюті Груп', 'contact_person': 'Марина Лозинська', 'phone': '+380442001005', 'email': 'eco@beautygroup.ua'}
    ],
    'supplies': [
        {'id': 1, 'supplier': 'Бьюті Опт', 'employee': 'Савчук Андрій', 'supply_date': '2026-09-01', 'total_cost': 18950.00},
        {'id': 2, 'supplier': 'КосмоЛогістик', 'employee': 'Савчук Андрій', 'supply_date': '2026-09-15', 'total_cost': 13725.00},
        {'id': 3, 'supplier': 'Ліра Дистрибуція', 'employee': 'Савчук Андрій', 'supply_date': '2026-10-05', 'total_cost': 28100.00},
        {'id': 4, 'supplier': 'Глем Трейд', 'employee': 'Шевченко Олена', 'supply_date': '2026-10-20', 'total_cost': 16850.00},
        {'id': 5, 'supplier': 'Еко Бьюті Груп', 'employee': 'Савчук Андрій', 'supply_date': '2026-11-10', 'total_cost': 14775.00},
        {'id': 6, 'supplier': 'Бьюті Опт', 'employee': 'Савчук Андрій', 'supply_date': '2026-11-28', 'total_cost': 19100.00}
    ]
}

ORDERS_LIST = [
    {'order_id': 24, 'order_date': '2026-12-10 12:50:00', 'employee': 'Мельник Наталія', 'customer': 'Без клієнта', 'status': 'Оплачене', 'product': 'Гель для душу', 'quantity': 1, 'unit_price': 99.00, 'line_total': 99.00},
    {'order_id': 24, 'order_date': '2026-12-10 12:50:00', 'employee': 'Мельник Наталія', 'customer': 'Без клієнта', 'status': 'Оплачене', 'product': 'Дезодорант-спрей', 'quantity': 2, 'unit_price': 119.00, 'line_total': 238.00},
    {'order_id': 23, 'order_date': '2026-12-08 11:05:00', 'employee': 'Ткаченко Ірина', 'customer': 'Яковенко Людмила', 'status': 'Нове', 'product': 'Нічна маска для обличчя', 'quantity': 1, 'unit_price': 780.00, 'line_total': 780.00},
    {'order_id': 23, 'order_date': '2026-12-08 11:05:00', 'employee': 'Ткаченко Ірина', 'customer': 'Яковенко Людмила', 'status': 'Нове', 'product': 'Палетка тіней', 'quantity': 2, 'unit_price': 259.00, 'line_total': 518.00},
    {'order_id': 22, 'order_date': '2026-12-05 17:15:00', 'employee': 'Бондаренко Марія', 'customer': 'Кравець Оксана', 'status': 'Оплачене', 'product': 'Крем для рук', 'quantity': 2, 'unit_price': 89.00, 'line_total': 178.00},
    {'order_id': 22, 'order_date': '2026-12-05 17:15:00', 'employee': 'Бондаренко Марія', 'customer': 'Кравець Оксана', 'status': 'Оплачене', 'product': 'Крем для тіла', 'quantity': 1, 'unit_price': 135.00, 'line_total': 135.00},
    {'order_id': 22, 'order_date': '2026-12-05 17:15:00', 'employee': 'Бондаренко Марія', 'customer': 'Кравець Оксана', 'status': 'Оплачене', 'product': 'Лосьйон для тіла', 'quantity': 1, 'unit_price': 175.00, 'line_total': 175.00},
    {'order_id': 21, 'order_date': '2026-12-03 15:30:00', 'employee': 'Кравченко Олексій', 'customer': 'Гончаренко Світлана', 'status': 'Комплектується', 'product': 'Помада матова', 'quantity': 2, 'unit_price': 289.00, 'line_total': 578.00},
    {'order_id': 21, 'order_date': '2026-12-03 15:30:00', 'employee': 'Кравченко Олексій', 'customer': 'Гончаренко Світлана', 'status': 'Комплектується', 'product': 'Пудра компактна', 'quantity': 1, 'unit_price': 365.00, 'line_total': 365.00},
    {'order_id': 20, 'order_date': '2026-12-01 10:40:00', 'employee': 'Ткаченко Ірина', 'customer': 'Бойко Наталія', 'status': 'Відправлене', 'product': 'Міцелярна вода', 'quantity': 1, 'unit_price': 149.00, 'line_total': 149.00}
]

@app.route('/')
def index():
    return render_template('index.html',
                           orders_count=24,
                           total_revenue='17921.00',
                           products_count=len(MOCK_DATA['products']),
                           expiring_count=3)

@app.route('/tables')
def tables_hub():
    return render_template('tables_hub.html')

@app.route('/table/<table_name>')
def table_view(table_name):
    rows = MOCK_DATA.get(table_name, [])
    titles = {
        'products': 'Товари',
        'categories': 'Категорії косметики',
        'customers': 'Клієнти',
        'employees': 'Співробітники',
        'suppliers': 'Постачальники',
        'supplies': 'Поставки'
    }
    return render_template('table_view.html', table_name=table_name, title=titles.get(table_name, table_name), rows=rows)

@app.route('/add/<table_name>', methods=['GET', 'POST'])
def add_record(table_name):
    if request.method == 'POST':
        if table_name == 'customers':
            new_id = max(r['id'] for r in MOCK_DATA['customers']) + 1
            MOCK_DATA['customers'].append({
                'id': new_id,
                'first_name': request.form['first_name'],
                'last_name': request.form['last_name'],
                'phone': request.form['phone'],
                'email': request.form.get('email') or None,
                'discount_card': request.form.get('discount_card') or None
            })
            flash('Нового клієнта успішно додано до таблиці customers.', 'success')
            return redirect(url_for('table_view', table_name='customers'))

        elif table_name == 'products':
            new_id = max(r['id'] for r in MOCK_DATA['products']) + 1
            MOCK_DATA['products'].append({
                'id': new_id,
                'name': request.form['name'],
                'brand': request.form['brand'],
                'category': request.form['category'],
                'price': float(request.form['price']),
                'stock_quantity': int(request.form['stock_quantity']),
                'volume_ml': int(request.form['volume_ml']) if request.form.get('volume_ml') else None,
                'expiration_date': request.form['expiration_date']
            })
            flash('Новий товар успішно додано до таблиці products.', 'success')
            return redirect(url_for('table_view', table_name='products'))

        elif table_name == 'categories':
            new_id = max(r['id'] for r in MOCK_DATA['categories']) + 1
            MOCK_DATA['categories'].append({
                'id': new_id,
                'category_name': request.form['category_name'],
                'description': request.form.get('description', '')
            })
            flash('Нову категорію успішно додано.', 'success')
            return redirect(url_for('table_view', table_name='categories'))

        elif table_name == 'employees':
            new_id = max(r['id'] for r in MOCK_DATA['employees']) + 1
            MOCK_DATA['employees'].append({
                'id': new_id,
                'first_name': request.form['first_name'],
                'last_name': request.form['last_name'],
                'position': request.form['position'],
                'phone': request.form.get('phone', '')
            })
            flash('Нового співробітника успішно додано.', 'success')
            return redirect(url_for('table_view', table_name='employees'))

        elif table_name == 'suppliers':
            new_id = max(r['id'] for r in MOCK_DATA['suppliers']) + 1
            MOCK_DATA['suppliers'].append({
                'id': new_id,
                'company_name': request.form['company_name'],
                'contact_person': request.form.get('contact_person', ''),
                'phone': request.form['phone'],
                'email': request.form.get('email', '')
            })
            flash('Нового постачальника успішно додано до таблиці suppliers.', 'success')
            return redirect(url_for('table_view', table_name='suppliers'))

        elif table_name == 'orders':
            prod_id = int(request.form['product_id'])
            qty = int(request.form['quantity'])
            prod = next(p for p in MOCK_DATA['products'] if p['id'] == prod_id)
            if qty > prod['stock_quantity']:
                flash('Недостатньо товару на складі (тригер бази даних відхилив операцію).', 'danger')
                return render_template('form.html', table_name='orders', products=MOCK_DATA['products'], customers=MOCK_DATA['customers'], employees=MOCK_DATA['employees'], categories=MOCK_DATA['categories'])
            prod['stock_quantity'] -= qty
            total = prod['price'] * qty
            ORDERS_LIST.insert(0, {
                'order_id': 25,
                'order_date': '2026-12-13 14:25:00',
                'employee': request.form['employee'],
                'customer': request.form['customer'],
                'status': 'Оплачене',
                'product': prod['name'],
                'quantity': qty,
                'unit_price': prod['price'],
                'line_total': total
            })
            flash(f'Замовлення №25 оформлено. Списано {qty} од. товару зі складу. До сплати: {total:.2f} грн.', 'success')
            return redirect(url_for('reports'))

    return render_template('form.html',
                           table_name=table_name,
                           products=MOCK_DATA['products'],
                           customers=MOCK_DATA['customers'],
                           employees=MOCK_DATA['employees'],
                           categories=MOCK_DATA['categories'])

@app.route('/delete/<table_name>/<int:item_id>')
def delete_record(table_name, item_id):
    if table_name == 'categories':
        flash('Неможливо видалити: запис використовується в інших таблицях (порушення FOREIGN KEY).', 'danger')
    elif table_name in MOCK_DATA:
        MOCK_DATA[table_name] = [r for r in MOCK_DATA[table_name] if r['id'] != item_id]
        flash('Запис успішно видалено.', 'success')
    return redirect(url_for('table_view', table_name=table_name))

@app.route('/reports')
def reports():
    return render_template('reports.html', orders=ORDERS_LIST)

if __name__ == '__main__':
    app.run(debug=True, port=5000)