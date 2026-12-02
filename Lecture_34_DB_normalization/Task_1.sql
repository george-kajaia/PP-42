DROP TABLE IF EXISTS visits;
DROP TABLE IF EXISTS medical_procedures;
DROP TABLE IF EXISTS rooms;
DROP TABLE IF EXISTS doctors;
DROP TABLE IF EXISTS specialties;
DROP TABLE IF EXISTS patients;


CREATE TABLE specialties(
	id serial primary key,
	name varchar(50) not null
);

CREATE TABLE doctors(
	id serial primary key,
	name varchar(50) not null,
	specialty_id int not null,

    CONSTRAINT fk_doctors_specialties FOREIGN KEY (specialty_id) REFERENCES specialties(id)	
);

CREATE TABLE rooms(
	id serial primary key,
	name varchar(50) not null
);

CREATE TABLE medical_procedures(
	id serial primary key,
	name varchar(50) not null
);

CREATE TABLE patients(
	id varchar(10) primary key,
	name varchar(50) not null,
	phone varchar(15) not null
);


CREATE TABLE visits(
	id varchar(10) primary key,
	date timestamp not null,	
	patient_id varchar(10) not null,
	doctor_id int  not null,
	room_id int not null,	
	medical_procedure_id int not null,	
	total_cost decimal not null,

	CONSTRAINT fk_visits_patients FOREIGN KEY (patient_id) REFERENCES patients(id),
	CONSTRAINT fk_visits_doctors FOREIGN KEY (doctor_id) REFERENCES doctors(id),
	CONSTRAINT fk_visits_rooms FOREIGN KEY (room_id) REFERENCES rooms(id),
	CONSTRAINT fk_visits_medical_procedures FOREIGN KEY (medical_procedure_id) REFERENCES medical_procedures(id)
);

Insert into specialties(name)values ('თერაპევტი'), ('კარდიოლოგი');
Insert into doctors(name, specialty_id)values ('ნინო გოგოლაძე', 1), ('გიორგი ბერიძე', 2);
Insert into rooms(name)values ('Room 101'), ('Room 204');
Insert into medical_procedures(name)values ('კონსულტაცია, სისხლის ანალიზი'), ('ეკგ, ექოსკოპია'),('კონსულტაცია'), ('კონსულტაცია, ეკგ');
Insert into patients(id, name, phone)values ('P-1', 'თამარ კაპანაძე', '555 111 222'), ('P-2', 'დავით მაისურაძე', '555 222 333'), ('P-3', 'ანა წერეთელი', '555 666 777');

Insert into visits(id, date, patient_id, doctor_id, room_id, medical_procedure_id, total_cost)values 
('V-10', '2026-10-05', 'P-1', 1, 1, 1, 120),
('V-11', '2026-10-12', 'P-1', 2, 2, 2, 180),
('V-12', '2026-10-15', 'P-2', 1, 1, 3, 70),
('V-13', '2026-10-18', 'P-3', 2, 2, 4, 140);


Select 
	v.id as visit_id,
	v.patient_id,
	p.name as patient_id,
	p.phone as patient_phone,
	d.name as doctor_name,
	s.name as doctor_specialty,
	r.name as clinic_room,
	v.date as visit_date,
	mp.name as procedures_done,
	v.total_cost
From visits v
	inner join patients as p on p.id = v.patient_id
	inner join doctors as d on d.id = v.doctor_id
	inner join specialties as s on s.id = d.specialty_id
	inner join rooms as r on r.id = v.room_id
	inner join medical_procedures mp on mp.id = v.medical_procedure_id;
