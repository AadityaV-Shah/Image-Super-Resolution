create database UG_project;
use UG_project;

CREATE TABLE users (
    email VARCHAR(50) NOT NULL,
    password VARCHAR(255) NOT NULL
);

insert into users (email, password)
values ('a@gmail.com', 'speedkilla');

select * from users;