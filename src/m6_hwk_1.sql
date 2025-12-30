-- Filename: m6_hwk_1.sql
-- Author: Colorado Online
-- Student Name: [Enter your full name here]

CREATE DATABASE m6hwk1db;
USE m6hwk1db;

CREATE TABLE toys (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age_range VARCHAR(20) NOT NULL
);

INSERT INTO toys (name, age_range)
VALUES
    ('Building Blocks', 'Toddler'),
    ('Remote Control Car', 'Teenager'),
    ('Puzzle Cube', 'Teenager'),
    ('Board Game', 'Adult'),
    ('Stuffed Animal', 'Toddler');


CREATE USER 'm6hwk1'@'%' IDENTIFIED BY 'Easy123';
GRANT ALL PRIVILEGES ON m6hwk1db.* TO 'm6hwk1'@'%';