-- =====================================================
-- База даних магазину косметики (MySQL 8.0.16+)
-- Запуск у HeidiSQL: відкрити файл (Ctrl+O) і натиснути F9
-- =====================================================
DROP DATABASE IF EXISTS cosmetics_store;
CREATE DATABASE cosmetics_store CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE cosmetics_store;

-- ---------- 1. ТАБЛИЦІ ----------

CREATE TABLE categories (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(100) NOT NULL,
    description   TEXT
) ENGINE=InnoDB;

CREATE TABLE suppliers (
    id             INT AUTO_INCREMENT PRIMARY KEY,
    company_name   VARCHAR(150) NOT NULL,
    contact_person VARCHAR(100),
    phone          VARCHAR(20) NOT NULL,
    email          VARCHAR(100)
) ENGINE=InnoDB;

CREATE TABLE employees (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name  VARCHAR(50) NOT NULL,
    position   VARCHAR(50),
    phone      VARCHAR(20)
) ENGINE=InnoDB;

CREATE TABLE customers (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    first_name    VARCHAR(50) NOT NULL,
    last_name     VARCHAR(50) NOT NULL,
    phone         VARCHAR(20),
    email         VARCHAR(100),
    discount_card VARCHAR(20)
) ENGINE=InnoDB;

CREATE TABLE order_statuses (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    status_name VARCHAR(50) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE products (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    name            VARCHAR(150) NOT NULL,
    brand           VARCHAR(100),
    category_id     INT,
    price           DECIMAL(10,2) NOT NULL,
    stock_quantity  INT NOT NULL,
    volume_ml       INT,
    expiration_date DATE,
    CONSTRAINT fk_products_category FOREIGN KEY (category_id) REFERENCES categories(id),
    CONSTRAINT chk_products_price CHECK (price >= 0)
) ENGINE=InnoDB;

CREATE TABLE supplies (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    supplier_id INT,
    employee_id INT,
    supply_date DATE NOT NULL,
    total_cost  DECIMAL(10,2),
    CONSTRAINT fk_supplies_supplier FOREIGN KEY (supplier_id) REFERENCES suppliers(id),
    CONSTRAINT fk_supplies_employee FOREIGN KEY (employee_id) REFERENCES employees(id)
) ENGINE=InnoDB;

CREATE TABLE supply_items (
    id             INT AUTO_INCREMENT PRIMARY KEY,
    supply_id      INT,
    product_id     INT,
    quantity       INT NOT NULL,
    purchase_price DECIMAL(10,2) NOT NULL,
    CONSTRAINT fk_supply_items_supply  FOREIGN KEY (supply_id)  REFERENCES supplies(id),
    CONSTRAINT fk_supply_items_product FOREIGN KEY (product_id) REFERENCES products(id)
) ENGINE=InnoDB;

CREATE TABLE orders (
    id             INT AUTO_INCREMENT PRIMARY KEY,
    customer_id    INT,
    employee_id    INT,
    status_id      INT,
    order_date     DATETIME NOT NULL,
    payment_method VARCHAR(50),
    total_amount   DECIMAL(10,2),
    CONSTRAINT fk_orders_customer FOREIGN KEY (customer_id) REFERENCES customers(id),
    CONSTRAINT fk_orders_employee FOREIGN KEY (employee_id) REFERENCES employees(id),
    CONSTRAINT fk_orders_status   FOREIGN KEY (status_id)   REFERENCES order_statuses(id)
) ENGINE=InnoDB;

CREATE TABLE order_items (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    order_id   INT,
    product_id INT,
    quantity   INT NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL,
    CONSTRAINT fk_order_items_order   FOREIGN KEY (order_id)   REFERENCES orders(id),
    CONSTRAINT fk_order_items_product FOREIGN KEY (product_id) REFERENCES products(id)
) ENGINE=InnoDB;

-- Додаткові індекси (згадані в пункті 2.3)
CREATE INDEX idx_products_expiration ON products (expiration_date);
CREATE INDEX idx_orders_order_date   ON orders (order_date);

-- ---------- 2. ТЕСТОВІ ДАНІ ----------

INSERT INTO categories (category_name, description) VALUES
('Догляд за обличчям', 'Креми, сироватки, маски та засоби для очищення шкіри обличчя'),
('Догляд за тілом', 'Креми, лосьйони, гелі для душу та скраби'),
('Декоративна косметика', 'Туш, помада, тональні засоби, пудра та тіні'),
('Парфумерія', 'Туалетна та парфумована вода, дезодоранти'),
('Догляд за волоссям', 'Шампуні, кондиціонери, маски та олії для волосся'),
('Догляд за руками та нігтями', 'Креми для рук, лаки та засоби для манікюру');

INSERT INTO suppliers (company_name, contact_person, phone, email) VALUES
('Бьюті Опт', 'Ірина Коваленко', '+380442001001', 'sales@beautyopt.ua'),
('КосмоЛогістик', 'Олег Мельник', '+380442001002', 'order@cosmologistic.ua'),
('Ліра Дистрибуція', 'Світлана Гринь', '+380442001003', 'info@lira-distr.ua'),
('Глем Трейд', 'Андрій Остапенко', '+380442001004', 'manager@glemtrade.ua'),
('Еко Бьюті Груп', 'Марина Лозинська', '+380442001005', 'eco@beautygroup.ua');

INSERT INTO employees (first_name, last_name, position, phone) VALUES
('Олена', 'Шевченко', 'Адміністратор', '+380501000001'),
('Марія', 'Бондаренко', 'Продавець-консультант', '+380501000002'),
('Ірина', 'Ткаченко', 'Продавець-консультант', '+380501000003'),
('Олексій', 'Кравченко', 'Продавець-консультант', '+380501000004'),
('Наталія', 'Мельник', 'Касир', '+380501000005'),
('Андрій', 'Савчук', 'Менеджер із закупівель', '+380501000006');

INSERT INTO customers (first_name, last_name, phone, email, discount_card) VALUES
('Дмитро', 'Петренко', '+380671110001', 'petrenko@mail.ua', 'DC-1001'),
('Володимир', 'Лисенко', '+380671110002', 'lysenko@mail.ua', NULL),
('Тетяна', 'Савченко', '+380671110003', 'savchenko@mail.ua', 'DC-1003'),
('Світлана', 'Гончаренко', '+380671110004', 'honcharenko@mail.ua', 'DC-1004'),
('Олександр', 'Мельничук', '+380671110005', NULL, NULL),
('Оксана', 'Кравець', '+380671110006', 'kravets@mail.ua', 'DC-1006'),
('Юрій', 'Руденко', '+380671110007', NULL, NULL),
('Людмила', 'Яковенко', '+380671110008', 'yakovenko@mail.ua', 'DC-1008'),
('Артем', 'Ковальчук', '+380671110009', 'kovalchuk@mail.ua', NULL),
('Ірина', 'Шевчук', '+380671110010', 'shevchuk@mail.ua', 'DC-1010'),
('Валентина', 'Поліщук', '+380671110011', NULL, 'DC-1011'),
('Наталія', 'Бойко', '+380671110012', 'boyko@mail.ua', NULL);

INSERT INTO order_statuses (status_name) VALUES
('Нове'), ('Оплачене'), ('Комплектується'), ('Відправлене'), ('Виконане'), ('Скасоване');

-- Товари (частина має термін придатності, що спливає в найближчі 30 днів)
INSERT INTO products (name, brand, category_id, price, stock_quantity, volume_ml, expiration_date) VALUES
('Зволожувальний крем для обличчя', 'Nivea', 1, 189.00, 45, 50, '2028-03-01'),
('Міцелярна вода', 'Garnier', 1, 149.00, 60, 400, '2028-06-15'),
('Сироватка з вітаміном С', 'The Ordinary', 1, 420.00, 25, 30, '2027-09-30'),
('Гель для вмивання', 'CeraVe', 1, 395.00, 30, 236, '2027-11-20'),
('Нічна маска для обличчя', 'Laneige', 1, 780.00, 12, 70, DATE_ADD(CURDATE(), INTERVAL 14 DAY)),
('Крем для тіла', 'Dove', 2, 135.00, 50, 250, '2028-01-10'),
('Гель для душу', 'Palmolive', 2, 99.00, 80, 500, '2028-05-05'),
('Скраб для тіла', 'Garnier', 2, 210.00, 20, 200, '2027-08-12'),
('Лосьйон для тіла', 'Nivea', 2, 175.00, 35, 400, DATE_ADD(CURDATE(), INTERVAL 25 DAY)),
('Туш для вій', 'Maybelline', 3, 349.00, 40, 10, '2027-10-01'),
('Помада матова', 'Revlon', 3, 289.00, 38, NULL, '2028-02-14'),
('Тональний крем', 'Maybelline', 3, 399.00, 28, 30, '2027-12-31'),
('Пудра компактна', 'Max Factor', 3, 365.00, 22, NULL, '2028-04-20'),
('Палетка тіней', 'Essence', 3, 259.00, 15, NULL, '2028-07-01'),
('Туалетна вода жіноча', 'Avon', 4, 599.00, 18, 50, '2029-12-31'),
('Парфумована вода чоловіча', 'Adidas', 4, 450.00, 14, 100, '2029-06-30'),
('Дезодорант-спрей', 'Rexona', 4, 119.00, 70, 150, '2028-09-09'),
('Шампунь відновлювальний', 'Pantene', 5, 165.00, 55, 400, '2028-03-18'),
('Кондиціонер для волосся', 'Pantene', 5, 159.00, 48, 360, '2028-03-18'),
('Маска для волосся', 'Elseve', 5, 189.00, 33, 300, DATE_ADD(CURDATE(), INTERVAL 9 DAY)),
('Олія для волосся', 'Gliss Kur', 5, 245.00, 17, 100, '2027-10-10'),
('Крем для рук', 'Nivea', 6, 89.00, 90, 75, '2028-02-02'),
('Лак для нігтів', 'Essie', 6, 199.00, 42, 13, '2028-11-11'),
('Засіб для зняття лаку', 'Eveline', 6, 79.00, 60, 100, '2027-07-07');

-- Поставки
INSERT INTO supplies (supplier_id, employee_id, supply_date) VALUES
(1, 6, '2026-09-01'),
(2, 6, '2026-09-15'),
(3, 6, '2026-10-05'),
(4, 1, '2026-10-20'),
(5, 6, '2026-11-10'),
(1, 6, '2026-11-28');

INSERT INTO supply_items (supply_id, product_id, quantity, purchase_price) VALUES
(1, 1, 50, 115.00), (1, 2, 60, 90.00),  (1, 3, 30, 260.00),
(2, 6, 60, 80.00),  (2, 7, 100, 58.00), (2, 8, 25, 125.00),
(3, 10, 40, 210.00),(3, 11, 40, 175.00),(3, 12, 30, 240.00),(3, 13, 25, 220.00),
(4, 15, 20, 360.00),(4, 16, 15, 270.00),(4, 17, 80, 70.00),
(5, 18, 60, 100.00),(5, 19, 50, 95.00), (5, 20, 35, 115.00),
(6, 4, 30, 235.00), (6, 5, 15, 470.00), (6, 22, 100, 50.00);

-- Замовлення (customer_id, employee_id, status_id, order_date, payment_method)
INSERT INTO orders (customer_id, employee_id, status_id, order_date, payment_method) VALUES
(1, 2, 5, '2026-09-03 11:20:00', 'Картка'),
(2, 3, 5, '2026-09-07 15:45:00', 'Готівка'),
(NULL, 5, 5, '2026-09-12 12:10:00', 'Готівка'),
(3, 2, 5, '2026-09-19 17:30:00', 'Картка'),
(4, 3, 5, '2026-09-25 10:05:00', 'Онлайн'),
(5, 4, 5, '2026-10-02 14:25:00', 'Картка'),
(1, 2, 5, '2026-10-06 16:40:00', 'Картка'),
(NULL, 5, 6, '2026-10-11 13:15:00', 'Готівка'),
(6, 4, 5, '2026-10-15 11:50:00', 'Онлайн'),
(7, 2, 5, '2026-10-20 18:05:00', 'Картка'),
(2, 3, 5, '2026-10-27 12:35:00', 'Картка'),
(8, 4, 5, '2026-11-02 10:20:00', 'Онлайн'),
(9, 2, 5, '2026-11-05 15:10:00', 'Картка'),
(3, 3, 5, '2026-11-09 17:55:00', 'Готівка'),
(10, 4, 5, '2026-11-14 11:30:00', 'Картка'),
(NULL, 5, 5, '2026-11-18 14:00:00', 'Готівка'),
(1, 3, 5, '2026-11-21 16:20:00', 'Онлайн'),
(11, 4, 5, '2026-11-24 12:45:00', 'Картка'),
(5, 2, 5, '2026-11-28 13:25:00', 'Картка'),
(12, 3, 4, '2026-12-01 10:40:00', 'Онлайн'),
(4, 4, 3, '2026-12-03 15:30:00', 'Картка'),
(6, 2, 2, '2026-12-05 17:15:00', 'Картка'),
(8, 3, 1, '2026-12-08 11:05:00', 'Онлайн'),
(NULL, 5, 2, '2026-12-10 12:50:00', 'Готівка');

-- Позиції замовлень (ціна = поточна ціна товару)
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(1, 1, 2, 189.00), (1, 2, 1, 149.00),
(2, 10, 1, 349.00), (2, 22, 2, 89.00),
(3, 7, 3, 99.00),
(4, 3, 1, 420.00), (4, 4, 1, 395.00),
(5, 15, 1, 599.00), (5, 17, 2, 119.00),
(6, 18, 2, 165.00), (6, 19, 2, 159.00), (6, 20, 1, 189.00),
(7, 11, 1, 289.00), (7, 12, 1, 399.00),
(8, 16, 1, 450.00),
(9, 6, 2, 135.00), (9, 8, 1, 210.00),
(10, 13, 1, 365.00), (10, 14, 1, 259.00), (10, 23, 2, 199.00),
(11, 2, 2, 149.00), (11, 22, 3, 89.00),
(12, 5, 1, 780.00), (12, 3, 1, 420.00),
(13, 21, 2, 245.00), (13, 18, 1, 165.00),
(14, 9, 2, 175.00), (14, 7, 2, 99.00),
(15, 12, 2, 399.00), (15, 10, 2, 349.00),
(16, 24, 2, 79.00), (16, 23, 1, 199.00),
(17, 1, 1, 189.00), (17, 4, 2, 395.00),
(18, 15, 1, 599.00), (18, 16, 1, 450.00),
(19, 20, 2, 189.00), (19, 19, 1, 159.00),
(20, 3, 2, 420.00), (20, 2, 1, 149.00),
(21, 11, 2, 289.00), (21, 13, 1, 365.00),
(22, 6, 1, 135.00), (22, 9, 1, 175.00), (22, 22, 2, 89.00),
(23, 5, 1, 780.00), (23, 14, 2, 259.00),
(24, 17, 2, 119.00), (24, 7, 1, 99.00);

-- Підсумкові суми обчислюються з позицій
UPDATE supplies s
SET total_cost = (SELECT SUM(si.quantity * si.purchase_price) FROM supply_items si WHERE si.supply_id = s.id)
WHERE s.id > 0;

UPDATE orders o
SET total_amount = (SELECT SUM(oi.quantity * oi.unit_price) FROM order_items oi WHERE oi.order_id = o.id)
WHERE o.id > 0;

-- ---------- 3. ПЕРЕВІРКА ----------
SELECT 'categories' AS tbl, COUNT(*) AS rows_count FROM categories
UNION ALL SELECT 'suppliers', COUNT(*) FROM suppliers
UNION ALL SELECT 'employees', COUNT(*) FROM employees
UNION ALL SELECT 'customers', COUNT(*) FROM customers
UNION ALL SELECT 'order_statuses', COUNT(*) FROM order_statuses
UNION ALL SELECT 'products', COUNT(*) FROM products
UNION ALL SELECT 'supplies', COUNT(*) FROM supplies
UNION ALL SELECT 'supply_items', COUNT(*) FROM supply_items
UNION ALL SELECT 'orders', COUNT(*) FROM orders
UNION ALL SELECT 'order_items', COUNT(*) FROM order_items;