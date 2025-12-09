-- Ініціалізація бази даних для лабораторної роботи 10
-- База даних авто майстерні Ford (з лабораторної роботи 9)

-- Створення таблиці Клієнти
CREATE TABLE IF NOT EXISTS "Клієнти" (
    "Код_клієнта" SERIAL PRIMARY KEY,
    "Назва_компанії_клієнта" VARCHAR(100) NOT NULL,
    "Розрахунковий_рахунок" VARCHAR(20) NOT NULL UNIQUE,
    "Телефон" VARCHAR(20) NOT NULL,
    "Контактна_особа" VARCHAR(100) NOT NULL,
    "Адреса" VARCHAR(200) NOT NULL,
    CONSTRAINT check_phone_format CHECK ("Телефон" ~ '^\+?[0-9]{10,15}$')
);

-- Створення таблиці Автомобілі
CREATE TABLE IF NOT EXISTS "Автомобілі" (
    "Код_автомобіля" SERIAL PRIMARY KEY,
    "Марка_автомобіля" VARCHAR(20) NOT NULL CHECK ("Марка_автомобіля" IN ('fiesta', 'focus', 'fusion', 'mondeo')),
    "Вартість_нової_машини" DECIMAL(10, 2) NOT NULL CHECK ("Вартість_нової_машини" > 0),
    "Код_клієнта" INTEGER NOT NULL,
    CONSTRAINT fk_клієнт FOREIGN KEY ("Код_клієнта") 
        REFERENCES "Клієнти"("Код_клієнта") 
        ON DELETE CASCADE 
        ON UPDATE CASCADE
);

-- Створення таблиці Ремонт
CREATE TABLE IF NOT EXISTS "Ремонт" (
    "Код_ремонту" SERIAL PRIMARY KEY,
    "Дата_початку_ремонту" DATE NOT NULL DEFAULT CURRENT_DATE,
    "Код_автомобіля" INTEGER NOT NULL,
    "Тип_ремонту" VARCHAR(20) NOT NULL CHECK ("Тип_ремонту" IN ('гарантійний', 'плановий', 'капітальний')),
    "Вартість_однієї_години_ремонту" DECIMAL(10, 2) NOT NULL CHECK ("Вартість_однієї_години_ремонту" > 0),
    "Знижка" DECIMAL(5, 2) NOT NULL DEFAULT 0 CHECK ("Знижка" >= 0 AND "Знижка" <= 10),
    "Кількість_годин" DECIMAL(5, 2) NOT NULL CHECK ("Кількість_годин" > 0),
    CONSTRAINT fk_автомобіль FOREIGN KEY ("Код_автомобіля") 
        REFERENCES "Автомобілі"("Код_автомобіля") 
        ON DELETE CASCADE 
        ON UPDATE CASCADE
);

