CREATE DATABASE IF NOT EXISTS faculty_db CHARACTER SET utf8mb4;
USE faculty_db;

CREATE TABLE IF NOT EXISTS departments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL,
    department_code VARCHAR(20) NOT NULL UNIQUE,
    description TEXT,
    status VARCHAR(30) NOT NULL DEFAULT 'Active'
);

CREATE TABLE IF NOT EXISTS faculty (
    id INT AUTO_INCREMENT PRIMARY KEY,
    faculty_name VARCHAR(100) NOT NULL,
    email VARCHAR(254) NOT NULL UNIQUE,
    phone VARCHAR(15),
    designation VARCHAR(255) NOT NULL,
    department_id INT NOT NULL,
    status VARCHAR(30) NOT NULL DEFAULT 'Active',
    FOREIGN KEY (department_id) REFERENCES departments(id)
);
