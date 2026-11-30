DROP TABLE IF EXISTS books;

CREATE TABLE books(
	id serial primary key,
	title varchar(30) not null,
	author varchar(50) not null,
	price DECIMAL not null,
	published_year int not null,
	in_stock boolean default false
);


Insert Into books(title, author, price, published_year,	in_stock)values
('War and peace', 'L. Tolstoy', 76, 2026, true),
('Data Tutashkhia', 'Ch. Amirejibi', 100, 2019, true),
('Advanture of Salamura', 'A. Sulakauri', 40, 2026, true),
('White Deer', 'A. Sulakauri', 25, 2019, true),
('Python for beginners', 'George Kajaia', 25, 2019, true),
('Big Data Analysis', 'George Kajaia', 25, 2019, true),
('Physics Volume I', 'George Kajaia', 25, 2001, false),
('Physics Volume II', 'George Kajaia', 25, 2001, false);


-- SELECT WHERE ----------------------------------------------------------------------
Select *
From books
Where price > 50 and published_year > 2020;


-- LIKE ----------------------------------------------------------------------
Select *
From books
Where title like '%Python%' or title like '%Data%';


Select *
From books
Where Author like 'G%';


-- ILIKE ----------------------------------------------------------------------
Select *
From books
Where title ilike '%python%' or title ilike '%data%';


Select *
From books
Where Author ilike 'g%';


-- UPDATE ----------------------------------------------------------------------
Update books
Set price = price * 1.1 --10%-ს დამატება 
Where price < 30 and in_stock = true;

Select *
From books;


-- DELETE ----------------------------------------------------------------------
Select *
From books
Where in_stock = false and published_year < 2015;

Delete
From books
Where in_stock = false and published_year < 2015;

Select *
From books
Where in_stock = false and published_year < 2015;