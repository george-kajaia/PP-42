DROP TABLE IF EXISTS products;

CREATE TABLE products(
	id serial primary key,
	product_name varchar(50) not null,
	quantity int not null,
	price decimal not null
);

insert into products(product_name, quantity, price)values
('HP Laptop', 100, 100),
('Tesla model S', 100, 1000),
('Coat', 100, 50),
('Coat', 100, 150),
('Bread', 100, 2.5),
('Butter', 100, 5),
('Grape', 100, 3),
('Shirts', 100, 25),
('Ball', 100, 30),
('pencil', 100, 0.5);


SELECT sum(quantity) FROM products;
SELECT min(price) FROM products;
SELECT max(price) FROM products;
SELECT avg(price) FROM products;
SELECT SUM(price) FROM products;


CREATE INDEX idx_product_name ON products (product_name);

SELECT * FROM products;

CREATE INDEX idx_product_name___price_composite ON products (product_name, price);

Select *
From products
Where 
	product_name = 'pencil' and
	price = 0.5;

