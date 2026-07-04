CREATE DATABASE studentdb;

USE studentdb;

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    NAME VARCHAR(100),
    email VARCHAR(100)
);

CREATE DATABASE studentdb;

USE studentdb;

CREATE TABLE users(
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    PASSWORD VARCHAR(100) NOT NULL
);

INSERT INTO users(username, PASSWORD)
VALUES('admin', 'admin123');
INSERT INTO users(username, PASSWORD)
VALUES('Eshwar', '123');

SELECT * FROM students;
SELECT * FROM users;